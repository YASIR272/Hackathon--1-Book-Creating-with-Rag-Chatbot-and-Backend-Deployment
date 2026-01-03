import asyncio
from openai import AsyncOpenAI
from typing import Dict, Any, List
from src.models.query import ChatQuery, RetrievedContext
from src.services.embedding import QwenEmbeddingGenerator
from src.services.retrieval import QdrantRetrievalService
from src.config.settings import settings


class RAGAgent:
    """
    Main RAG agent that orchestrates the retrieval-augmented generation process
    """

    def __init__(self):
        self.embedding_generator = QwenEmbeddingGenerator()
        self.retrieval_service = QdrantRetrievalService()
        # Configure OpenAI client for generation via OpenRouter
        self.client = AsyncOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=settings.openrouter_api_key
        )

    async def process_query(self, chat_query: ChatQuery) -> Dict[str, Any]:
        """
        Process a chat query using the RAG pipeline
        """
        try:
            # Generate embedding for the query
            query_embedding = await self.embedding_generator.generate_embedding(chat_query.query_text)

            # Retrieve relevant context based on context mode
            if chat_query.context_mode == "selected_text" and chat_query.selected_text:
                # Use selected text context
                retrieved_contexts = await self.retrieval_service.search_with_filter(
                    query_embedding, chat_query.selected_text
                )
            else:
                # Use general book context
                retrieved_contexts = await self.retrieval_service.search(query_embedding)

            # Prepare context for generation
            context_text = "\n".join([ctx.content for ctx in retrieved_contexts])
            sources = [
                {
                    "document_path": ctx.source_document,
                    "section_title": ctx.section_title,
                    "similarity_score": ctx.similarity_score
                }
                for ctx in retrieved_contexts
            ]

            # Generate response using OpenRouter
            response = await self.generate_response(chat_query.query_text, context_text)

            return {
                "response_text": response,
                "sources": sources,
                "confidence_score": self.calculate_confidence_score(retrieved_contexts)
            }
        except Exception as e:
            raise Exception(f"Error in RAG processing: {str(e)}")

    async def generate_response(self, query: str, context: str) -> str:
        """
        Generate a response using the LLM based on query and context
        """
        try:
            # Prepare the prompt with context
            system_prompt = f"""
            You are a helpful assistant that answers questions based on the provided context.
            Only use the information provided in the context to answer the question.
            If the context doesn't contain enough information to answer the question,
            respond with: "I couldn't find relevant information in the book to answer this question."

            Context:
            {context}
            """

            response = await self.client.chat.completions.create(
                model=settings.openrouter_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": query}
                ],
                temperature=0.7,
                max_tokens=1000
            )

            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Error generating response: {str(e)}")

    def calculate_confidence_score(self, retrieved_contexts: List[RetrievedContext]) -> float:
        """
        Calculate a confidence score based on the similarity scores of retrieved contexts
        """
        if not retrieved_contexts:
            return 0.0

        # Calculate average similarity score
        avg_similarity = sum(ctx.similarity_score for ctx in retrieved_contexts) / len(retrieved_contexts)

        # Normalize to 0-1 range
        return min(1.0, avg_similarity)