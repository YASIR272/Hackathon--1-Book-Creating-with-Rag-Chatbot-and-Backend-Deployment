from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings
from src.api.v1.chat import router as chat_router
from src.api.v1.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="RAG Chatbot API",
        description="API for the Retrieval-Augmented Generation chatbot integrated with Docusaurus book",
        version="1.0.0",
        debug=settings.debug,
    )

    # Configure CORS middleware for Docusaurus frontend integration
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, specify your Docusaurus domain
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API routers
    app.include_router(chat_router, prefix="/api/v1", tags=["chat"])
    app.include_router(health_router, prefix="/api/v1", tags=["health"])

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
    )