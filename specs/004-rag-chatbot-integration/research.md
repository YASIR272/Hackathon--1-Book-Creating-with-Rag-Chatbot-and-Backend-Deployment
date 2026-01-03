# Research for RAG Chatbot Integration

## Decision: Qwen Embedding Model Selection
**Rationale**: Using Qwen embedding models as required by the specification. Qwen models are specifically mentioned in the requirements to ensure compatibility with the project constraints.
**Alternatives considered**:
- OpenAI embeddings (not allowed per constraints)
- Sentence Transformers models (not specified in requirements)
- Cohere embeddings (not specified in requirements)

## Decision: OpenRouter Model Selection for RAG
**Rationale**: Using OpenRouter API as required by the specification. OpenRouter provides access to various LLMs while meeting the project's constraint of not using direct OpenAI APIs.
**Alternatives considered**:
- Direct OpenAI API (prohibited by constraints)
- Anthropic Claude API (not specified in requirements)
- Self-hosted models via vLLM (not required by specification)

## Decision: Qdrant Cloud Free Tier Configuration
**Rationale**: Using Qdrant Cloud Free Tier as required by the specification to store document embeddings for the RAG system.
**Alternatives considered**:
- Self-hosted Qdrant (violates constraint to use Qdrant Cloud)
- Pinecone (violates constraint to use Qdrant)
- Weaviate Cloud (violates constraint to use Qdrant)

## Decision: FastAPI Backend Architecture
**Rationale**: Using FastAPI for the backend as specified in the requirements. FastAPI provides excellent performance for API endpoints and good integration with async operations needed for RAG.
**Alternatives considered**:
- Flask (slower performance than FastAPI)
- Django (overkill for API-only backend)
- Node.js/Express (not preferred for RAG processing)

## Decision: Docusaurus Chatbot Integration Approach
**Rationale**: Integrating the chatbot into Docusaurus as specified, with components that can be added to every page of the book.
**Alternatives considered**:
- Standalone chat interface (doesn't meet requirement for visibility on every page)
- Iframe embedding (less integrated than direct component integration)

## Decision: Text Selection and Context Handling
**Rationale**: Implementing text selection functionality that allows users to select text on the page and ask questions specifically about that content. This will involve JavaScript to capture the selection and send it with the query to the backend.
**Alternatives considered**:
- Highlighting with mouse events (less precise)
- Pre-defined text blocks (doesn't allow arbitrary selection)

## Decision: API Contract Design
**Rationale**: Designing a RESTful API with endpoints for chat queries that can handle both general book queries and selected-text queries. The API will follow standard practices for request/response patterns.
**Alternatives considered**:
- GraphQL (more complex than needed for this use case)
- WebSocket (not necessary for simple Q&A interactions)