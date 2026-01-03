import asyncio
from typing import List
from qdrant_client.http import models
from src.services.embedding import QwenEmbeddingGenerator
from src.services.retrieval import QdrantRetrievalService
from src.models.document import DocumentEmbedding


class DocumentLoader:
    """
    Service to load book content into the vector database
    """

    def __init__(self):
        self.embedding_generator = QwenEmbeddingGenerator()
        self.retrieval_service = QdrantRetrievalService()

    async def load_documents(self, documents: List[dict]):
        """
        Load documents into the Qdrant vector database
        """
        try:
            # Initialize the collection
            await self.retrieval_service.initialize_collection()

            # Prepare points for Qdrant
            points = []
            for i, doc in enumerate(documents):
                # Generate embedding for the document content
                embedding = await self.embedding_generator.generate_embedding(doc["content"])

                # Create a Qdrant point
                point = models.PointStruct(
                    id=i,
                    vector=embedding,
                    payload={
                        "content": doc["content"],
                        "source_document": doc.get("source_path", ""),
                        "section_title": doc.get("section_title", ""),
                        "metadata": doc.get("metadata", {})
                    }
                )
                points.append(point)

            # Upload points to Qdrant
            await self.retrieval_service.client.upload_points(
                collection_name=self.retrieval_service.collection_name,
                points=points
            )

            print(f"Successfully loaded {len(documents)} documents into Qdrant")
        except Exception as e:
            raise Exception(f"Error loading documents: {str(e)}")

    async def load_from_text_chunks(self, text_chunks: List[dict]):
        """
        Load text chunks into the vector database
        Each chunk should have: content, source_path, section_title
        """
        try:
            # Initialize the collection
            await self.retrieval_service.initialize_collection()

            # Prepare points for Qdrant
            points = []
            for i, chunk in enumerate(text_chunks):
                # Generate embedding for the chunk content
                embedding = await self.embedding_generator.generate_embedding(chunk["content"])

                # Create a Qdrant point
                point = models.PointStruct(
                    id=i,
                    vector=embedding,
                    payload={
                        "content": chunk["content"],
                        "source_document": chunk.get("source_path", ""),
                        "section_title": chunk.get("section_title", ""),
                        "metadata": chunk.get("metadata", {})
                    }
                )
                points.append(point)

            # Upload points to Qdrant
            await self.retrieval_service.client.upload_points(
                collection_name=self.retrieval_service.collection_name,
                points=points
            )

            print(f"Successfully loaded {len(text_chunks)} text chunks into Qdrant")
        except Exception as e:
            raise Exception(f"Error loading text chunks: {str(e)}")