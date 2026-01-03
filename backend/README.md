# RAG Chatbot Backend

This backend implements a Retrieval-Augmented Generation (RAG) chatbot that allows users to ask questions about book content. The system uses OpenRouter for LLM inference, Qwen models for embeddings, and Qdrant Cloud as the vector database.

## Architecture

- **FastAPI**: Web framework for the API endpoints
- **Qwen Embeddings**: Used for generating document and query embeddings
- **Qdrant Cloud**: Vector database for similarity search
- **OpenRouter**: LLM inference for response generation
- **RAG Pipeline**: Retrieval-Augmented Generation flow

## Features

1. **General Book Queries**: Users can ask questions about the entire book content
2. **Selected Text Queries**: Users can select text on the page and ask questions specifically about that content
3. **Citation Support**: Responses include sources and confidence scores
4. **Error Handling**: Graceful handling of various error conditions

## API Endpoints

- `POST /api/v1/chat/query` - Submit a query to the RAG system
- `GET /api/v1/health` - Check the health status of the API

## Environment Variables

Create a `.env` file with the following variables:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key
QDRANT_API_KEY=your_qdrant_api_key
QDRANT_URL=your_qdrant_cluster_url
QDRANT_COLLECTION_NAME=book_embeddings
DEBUG=false
LOG_LEVEL=info
```

## Running the Server

1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `.env` file
3. Run the server: `uvicorn src.api.main:app --reload`

## Running Tests

```bash
pytest
```