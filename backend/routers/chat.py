from fastapi import APIRouter, HTTPException
from typing import List
from backend.models.chat import ChatRequest, ChatResponse
from backend.services.rag import rag_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(chat_request: ChatRequest):
    """Handle chat requests with RAG context"""
    try:
        result = rag_service.generate_answer(
            query=chat_request.message,
            context_mode=chat_request.context_mode,
            selected_text=chat_request.selected_text
        )

        return ChatResponse(
            response=result["response"],
            sources=result["sources"],
            context_used=result["context_used"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat request: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "chat"}