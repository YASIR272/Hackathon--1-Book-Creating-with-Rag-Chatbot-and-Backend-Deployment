from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime


class DocumentEmbedding(BaseModel):
    """Vector representation of book content sections used for similarity search in the RAG process"""
    document_id: str
    content: str
    embedding_vector: List[float]
    source_path: str
    section_title: str
    metadata: Dict[str, str] = {}
    timestamp: datetime = datetime.now()

    class Config:
        schema_extra = {
            "example": {
                "document_id": "doc-123",
                "content": "Content of the document chunk...",
                "embedding_vector": [0.1, 0.2, 0.3, 0.4, 0.5],
                "source_path": "/docs/introduction.md",
                "section_title": "Introduction",
                "metadata": {
                    "page": "1",
                    "section": "1.1"
                }
            }
        }

    def __init__(self, **data):
        super().__init__(**data)
        # Validation: embedding_vector must have a fixed dimension (this is checked at the service level)
        # Validation: content must not be empty
        if not self.content.strip():
            raise ValueError("content must not be empty")