from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum


class ContextMode(str, Enum):
    general = "general"
    selected_text = "selected_text"


class ChatQuery(BaseModel):
    """Represents a user's question or input that triggers the RAG process"""
    query_text: str
    selected_text: Optional[str] = None
    context_mode: ContextMode = ContextMode.general
    session_id: Optional[str] = None
    timestamp: datetime = datetime.now()

    class Config:
        schema_extra = {
            "example": {
                "query_text": "What is the main concept discussed in this book?",
                "selected_text": "The main concept is about retrieval-augmented generation...",
                "context_mode": "selected_text",
                "session_id": "session-123"
            }
        }

    def __init__(self, **data):
        super().__init__(**data)
        # Validation: If context_mode is selected_text, selected_text must not be empty
        if self.context_mode == ContextMode.selected_text and not self.selected_text:
            raise ValueError("selected_text must not be empty when context_mode is 'selected_text'")


class RetrievedContext(BaseModel):
    """Book content segments retrieved from the vector database that are relevant to the user's query"""
    content: str
    source_document: str
    section_title: Optional[str] = None
    similarity_score: float
    chunk_id: str

    class Config:
        schema_extra = {
            "example": {
                "content": "Retrieved content from the book...",
                "source_document": "/docs/introduction.md",
                "section_title": "Introduction",
                "similarity_score": 0.85,
                "chunk_id": "chunk-123"
            }
        }

    def __init__(self, **data):
        super().__init__(**data)
        # Validation: content must not be empty
        if not self.content.strip():
            raise ValueError("content must not be empty")
        # Validation: similarity_score must be between 0.0 and 1.0
        if not 0.0 <= self.similarity_score <= 1.0:
            raise ValueError("similarity_score must be between 0.0 and 1.0")


class GeneratedResponse(BaseModel):
    """AI-generated answer based on the user's query and retrieved context"""
    response_id: str
    response_text: str
    sources: List[dict]
    confidence_score: float
    timestamp: datetime = datetime.now()

    class Config:
        schema_extra = {
            "example": {
                "response_id": "response-123",
                "response_text": "The main concept is...",
                "sources": [
                    {
                        "document_path": "/docs/introduction.md",
                        "section_title": "Introduction",
                        "similarity_score": 0.85
                    }
                ],
                "confidence_score": 0.92
            }
        }

    def __init__(self, **data):
        super().__init__(**data)
        # Validation: response_text must not be empty
        if not self.response_text.strip():
            raise ValueError("response_text must not be empty")
        # Validation: confidence_score must be between 0.0 and 1.0
        if not 0.0 <= self.confidence_score <= 1.0:
            raise ValueError("confidence_score must be between 0.0 and 1.0")