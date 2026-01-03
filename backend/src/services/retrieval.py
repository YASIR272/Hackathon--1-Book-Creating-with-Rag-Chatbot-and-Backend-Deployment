from typing import List, Optional
from qdrant_client import AsyncQdrantClient
from qdrant_client.http import models
from src.models.query import RetrievedContext
from src.config.settings import settings


class QdrantRetrievalService:
    """
    Service for similarity search using Qdrant vector database
    """

    def __init__(self):
        # Initialize Qdrant client
        self.client = AsyncQdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
            timeout=10  # 10 seconds timeout
        )
        self.collection_name = settings.qdrant_collection_name

    async def initialize_collection(self):
        """
        Initialize the collection if it doesn't exist
        """
        try:
            # Check if collection exists
            await self.client.get_collection(self.collection_name)
        except Exception:
            # Create collection if it doesn't exist
            # text-embedding-ada-002 produces 1536-dimensional vectors
            await self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE)
            )

    async def search(self, query_embedding: List[float], limit: int = 5) -> List[RetrievedContext]:
        """
        Search for similar content in the vector database
        """
        try:
            # Perform similarity search
            search_results = await self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit,
                with_payload=True
            )

            # Convert search results to RetrievedContext objects
            retrieved_contexts = []
            for result in search_results:
                retrieved_context = RetrievedContext(
                    content=result.payload.get("content", ""),
                    source_document=result.payload.get("source_document", ""),
                    section_title=result.payload.get("section_title", ""),
                    similarity_score=result.score,
                    chunk_id=str(result.id)
                )
                retrieved_contexts.append(retrieved_context)

            return retrieved_contexts
        except Exception as e:
            raise Exception(f"Error during similarity search: {str(e)}")

    async def search_with_filter(self, query_embedding: List[float], selected_text: str, limit: int = 5) -> List[RetrievedContext]:
        """
        Search for similar content with a filter for selected text context
        """
        try:
            # Perform similarity search without filter first
            search_results = await self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit * 2,  # Get more results to filter from
                with_payload=True
            )

            # Filter results based on content similarity to selected_text
            filtered_results = []
            selected_text_lower = selected_text.lower()

            for result in search_results:
                content = result.payload.get("content", "")
                if selected_text_lower in content.lower():
                    filtered_results.append(result)

                if len(filtered_results) >= limit:
                    break

            # If no results match the filter, return top results without filter
            if not filtered_results:
                filtered_results = search_results[:limit]

            # Convert search results to RetrievedContext objects
            retrieved_contexts = []
            for result in filtered_results:
                retrieved_context = RetrievedContext(
                    content=result.payload.get("content", ""),
                    source_document=result.payload.get("source_document", ""),
                    section_title=result.payload.get("section_title", ""),
                    similarity_score=result.score,
                    chunk_id=str(result.id)
                )
                retrieved_contexts.append(retrieved_context)

            return retrieved_contexts
        except Exception as e:
            raise Exception(f"Error during filtered similarity search: {str(e)}")