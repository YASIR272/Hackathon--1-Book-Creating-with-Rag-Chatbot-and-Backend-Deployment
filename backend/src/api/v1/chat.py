from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import uuid
from src.models.query import ChatQuery, GeneratedResponse
from src.services.rag_agent import RAGAgent
from src.config.settings import settings

router = APIRouter()
rag_agent = RAGAgent()


@router.post("/chat/query")
async def chat_query(chat_query: ChatQuery) -> Dict[str, Any]:
    """
    Submit a query to the RAG system
    """
    try:
        # Process the query using the RAG agent
        response = await rag_agent.process_query(chat_query)

        # Create the response object
        generated_response = GeneratedResponse(
            response_id=str(uuid.uuid4()),
            response_text=response.get("response_text", ""),
            sources=response.get("sources", []),
            confidence_score=response.get("confidence_score", 0.0)
        )

        return {
            "response_id": generated_response.response_id,
            "response_text": generated_response.response_text,
            "sources": generated_response.sources,
            "confidence_score": generated_response.confidence_score,
            "timestamp": generated_response.timestamp.isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail={
            "error": f"Error processing query: {str(e)}",
            "code": "INTERNAL_ERROR"
        })