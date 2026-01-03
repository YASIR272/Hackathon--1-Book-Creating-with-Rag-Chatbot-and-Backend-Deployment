from typing import List, Dict
from backend.services.vector_db import vector_db
from backend.services.embedding import embedding_service
from backend.services.llm import llm_service
from backend.services.document_processor import document_processor


class RAGService:
    def __init__(self):
        self.vector_db = vector_db
        self.embedding_service = embedding_service
        self.llm_service = llm_service
        self.document_processor = document_processor

    def index_documents(self):
        """Index all documents from the documentation directory"""
        from qdrant_client.http import models
        from qdrant_client.http.models import PointStruct
        import uuid

        # Get all documents
        documents = self.document_processor.process_all_documents()

        points = []
        for doc in documents:
            # Generate embedding for the content
            embedding = self.embedding_service.generate_embedding(doc["content"])

            # Create a Qdrant point
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "title": doc["title"],
                    "content": doc["content"],
                    "source": doc["source"],
                    "url": doc["url"]
                }
            )
            points.append(point)

        # Add all points to the vector database
        self.vector_db.add_embeddings(points)
        return len(points)

    def retrieve_context(self, query: str, limit: int = 5) -> List[Dict]:
        """Retrieve relevant context for a query"""
        # Generate embedding for the query
        query_embedding = self.embedding_service.generate_embedding(query)

        # Search in the vector database
        results = self.vector_db.search_embeddings(query_embedding, limit=limit)

        # Extract the context from the results
        contexts = []
        for result in results:
            payload = result["payload"]
            contexts.append({
                "id": result["id"],
                "title": payload.get("title", ""),
                "content": payload.get("content", ""),
                "source": payload.get("source", ""),
                "url": payload.get("url", ""),
                "score": result["score"]
            })

        return contexts

    def generate_answer(self, query: str, context_mode: str = "general", selected_text: str = None) -> Dict:
        """Generate an answer based on the query and context"""
        if context_mode == "selected_text" and selected_text:
            # Use only the selected text for context
            response = self.llm_service.generate_response_with_selected_text(query, selected_text)
            return {
                "response": response,
                "sources": [],
                "context_used": selected_text
            }
        else:
            # Use retrieved context from documentation
            contexts = self.retrieve_context(query)

            # Combine contexts into a single context string
            context_str = "\n\n".join([ctx["content"] for ctx in contexts])

            response = self.llm_service.generate_response(query, context_str)

            return {
                "response": response,
                "sources": contexts,
                "context_used": context_str
            }

# Global instance
rag_service = RAGService()