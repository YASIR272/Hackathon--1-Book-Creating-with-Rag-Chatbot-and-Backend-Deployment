import os
from typing import List, Optional
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import PointStruct
from dotenv import load_dotenv
import logging

load_dotenv()

class VectorDBService:
    def __init__(self):
        # Initialize Qdrant client - using cloud instance
        qdrant_url = os.getenv("QDRANT_URL")
        qdrant_api_key = os.getenv("QDRANT_API_KEY")

        if not qdrant_url or not qdrant_api_key:
            logging.warning("QDRANT_URL or QDRANT_API_KEY not set in environment variables.")
            self.client = None
            self.collection_name = "documentation_chunks"
            return

        try:
            self.client = QdrantClient(
                url=qdrant_url,
                api_key=qdrant_api_key,
                prefer_grpc=True
            )

            # Collection name for document embeddings
            self.collection_name = "documentation_chunks"

            # Initialize the collection if it doesn't exist
            self._init_collection()
        except Exception as e:
            logging.error(f"Failed to connect to Qdrant: {e}")
            self.client = None
            self.collection_name = "documentation_chunks"

    def _init_collection(self):
        """Initialize the Qdrant collection for storing document embeddings"""
        if not self.client:
            raise Exception("Qdrant client not initialized. Check environment variables.")

        try:
            # Check if collection exists
            self.client.get_collection(self.collection_name)
        except:
            # Create collection if it doesn't exist
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=768,  # Size for sentence-transformers embeddings
                    distance=models.Distance.COSINE
                )
            )

    def add_embeddings(self, points: List[PointStruct]):
        """Add embeddings to the collection"""
        if not self.client:
            raise Exception("Qdrant client not initialized. Check environment variables and connection.")

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search_embeddings(self, query_vector: List[float], limit: int = 5) -> List[dict]:
        """Search for similar embeddings in the collection"""
        if not self.client:
            raise Exception("Qdrant client not initialized. Check environment variables and connection.")

        search_result = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit
        )

        return [
            {
                "id": hit.id,
                "payload": hit.payload,
                "score": hit.score
            }
            for hit in search_result
        ]

    def delete_collection(self):
        """Delete the entire collection (useful for reindexing)"""
        if not self.client:
            raise Exception("Qdrant client not initialized. Check environment variables and connection.")

        self.client.delete_collection(self.collection_name)

    def get_points_count(self) -> int:
        """Get the number of points in the collection"""
        if not self.client:
            raise Exception("Qdrant client not initialized. Check environment variables and connection.")

        collection_info = self.client.get_collection(self.collection_name)
        return collection_info.points_count

# Global instance
vector_db = VectorDBService()