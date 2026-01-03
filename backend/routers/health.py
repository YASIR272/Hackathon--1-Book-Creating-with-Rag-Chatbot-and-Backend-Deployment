from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """General health check endpoint"""
    return {"status": "healthy", "service": "api"}