from fastapi import APIRouter
from backend.models.chat import IndexDocumentsResponse
from backend.services.rag import rag_service

router = APIRouter()


@router.post("/documents/index", response_model=IndexDocumentsResponse)
async def index_documents():
    """Index all documentation content into the vector database"""
    try:
        indexed_count = rag_service.index_documents()

        return IndexDocumentsResponse(
            indexed_count=indexed_count,
            message=f"Successfully indexed {indexed_count} document chunks"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error indexing documents: {str(e)}")


@router.get("/documents/count")
async def get_document_count():
    """Get the number of indexed documents"""
    try:
        count = rag_service.vector_db.get_points_count()
        return {"count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting document count: {str(e)}")