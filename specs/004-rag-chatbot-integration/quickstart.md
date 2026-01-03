# Quickstart Guide: RAG Chatbot Integration

## Prerequisites
- Python 3.11+
- Node.js 18+ (for Docusaurus)
- Access to OpenRouter API
- Qdrant Cloud account (Free Tier)
- Qwen embedding model access via OpenRouter

## Setup Backend

1. **Install Python dependencies**:
```bash
cd backend
pip install -r requirements.txt
```

2. **Set up environment variables**:
Create a `.env` file with:
```env
OPENROUTER_API_KEY=your_openrouter_api_key
QDRANT_API_KEY=your_qdrant_api_key
QDRANT_URL=your_qdrant_cluster_url
QDRANT_COLLECTION_NAME=book_embeddings
```

3. **Run the backend**:
```bash
cd backend
uvicorn src.api.main:app --reload --port 8000
```

## Setup Frontend Integration

1. **Install Docusaurus dependencies**:
```bash
cd frontend_book
npm install
```

2. **Integrate the chatbot component**:
The chatbot component is automatically added to all pages through the Docusaurus theme configuration.

3. **Run the Docusaurus site**:
```bash
cd frontend_book
npm run start
```

## API Usage

The backend provides a REST API at `http://localhost:8000/api/v1`:

### Submit a query:
```bash
curl -X POST http://localhost:8000/api/v1/chat/query \
  -H "Content-Type: application/json" \
  -d '{
    "query_text": "What is the main concept discussed in this book?",
    "context_mode": "general"
  }'
```

### Query with selected text:
```bash
curl -X POST http://localhost:8000/api/v1/chat/query \
  -H "Content-Type: application/json" \
  -d '{
    "query_text": "Explain this concept in more detail?",
    "selected_text": "The main concept is about retrieval-augmented generation...",
    "context_mode": "selected_text"
  }'
```

## Development

1. **Run tests**:
```bash
cd backend
pytest
```

2. **Load book content into vector database**:
```bash
cd backend
python -m src.services.document_loader
```

## Deployment

1. **Build backend Docker image**:
```bash
cd backend
docker build -t rag-chatbot-backend .
```

2. **Deploy with docker-compose**:
```bash
docker-compose up -d
```