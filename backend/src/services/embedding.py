import asyncio
from typing import List
from openai import AsyncOpenAI
from src.config.settings import settings


class QwenEmbeddingGenerator:
    """
    Service to generate embeddings using Qwen models via OpenRouter
    """

    def __init__(self):
        # Configure OpenAI client to use OpenRouter
        self.client = AsyncOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=settings.openrouter_api_key
        )

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text using Qwen model
        """
        try:
            # Use the embedding model specified in settings
            response = await self.client.embeddings.create(
                model=settings.embedding_model,
                input=text
            )

            # Extract the embedding from the response
            embedding = response.data[0].embedding
            return embedding
        except Exception as e:
            raise Exception(f"Error generating embedding: {str(e)}")

    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        """
        embeddings = []
        for text in texts:
            embedding = await self.generate_embedding(text)
            embeddings.append(embedding)
        return embeddings