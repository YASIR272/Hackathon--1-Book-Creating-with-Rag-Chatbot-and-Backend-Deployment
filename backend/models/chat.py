from pydantic import BaseModel
from typing import List, Optional


class ChatRequest(BaseModel):
    message: str
    context_mode: str  # "general" or "selected_text"
    selected_text: Optional[str] = None
    page_url: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    sources: List[dict]
    context_used: str


class IndexDocumentsResponse(BaseModel):
    indexed_count: int
    message: str