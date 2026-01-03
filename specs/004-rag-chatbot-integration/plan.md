# Implementation Plan: RAG Chatbot Integration

**Branch**: `004-rag-chatbot-integration` | **Date**: 2026-01-01 | **Spec**: [specs/004-rag-chatbot-integration/spec.md](spec.md)
**Input**: Feature specification from `/specs/004-rag-chatbot-integration/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Integrate a Retrieval-Augmented Generation (RAG) chatbot into the Docusaurus book that allows users to ask questions about book content. The system will use a FastAPI backend with OpenRouter for LLM inference, Qwen models for embeddings, and Qdrant Cloud as the vector database. The chatbot will support both general book queries and queries about user-selected text.

## Technical Context

**Language/Version**: Python 3.11, JavaScript/TypeScript for frontend components
**Primary Dependencies**: FastAPI, Qwen embedding models, Qdrant vector database, OpenRouter API, Docusaurus, React
**Storage**: Qdrant Cloud vector database for embeddings, Docusaurus for static content
**Testing**: pytest for backend API tests, Jest for frontend component tests
**Target Platform**: Web application (Docusaurus frontend + FastAPI backend)
**Project Type**: Web application (frontend + backend)
**Performance Goals**: <10 second response time for queries, 90%+ accuracy in relevant content retrieval
**Constraints**: Must use Qdrant Cloud Free Tier, OpenRouter API, Qwen embedding models; integrate with existing Docusaurus book
**Scale/Scope**: Support 100+ concurrent users, handle book content of varying sizes

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **Spec-First, AI-Native Development**: ✅ Confirmed - following comprehensive spec from spec.md
2. **Grounded, Non-Hallucinatory Content**: ✅ Confirmed - RAG system ensures responses are grounded in book content
3. **Reproducible and Deployable Outputs**: ✅ Confirmed - using standard FastAPI, Docusaurus, and cloud services
4. **Developer-Focused Clarity**: ✅ Confirmed - using clear architecture with defined API contracts
5. **Secure Handling of Secrets**: ✅ Confirmed - using environment variables for API keys (OpenRouter, Qdrant)
6. **RAG-First Architecture**: ✅ Confirmed - default answers use full indexed book content, selected-text mode for specific text

**Post-Design Check**: All constitution principles validated and implemented in the design.

## Project Structure

### Documentation (this feature)

```text
specs/004-rag-chatbot-integration/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── query.py          # Query and response data models
│   │   └── document.py       # Document and embedding models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── embedding.py      # Qwen embedding generation
│   │   ├── retrieval.py      # Qdrant vector search
│   │   ├── rag_agent.py      # RAG logic and OpenRouter integration
│   │   └── document_loader.py # Book content loading
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── chat.py       # Chat endpoints
│   │   │   └── health.py     # Health check endpoints
│   │   └── main.py           # FastAPI app entry point
│   └── config/
│       ├── __init__.py
│       └── settings.py       # Configuration and settings
├── tests/
│   ├── unit/
│   │   ├── test_embedding.py
│   │   ├── test_retrieval.py
│   │   └── test_rag_agent.py
│   ├── integration/
│   │   ├── test_chat_endpoints.py
│   │   └── test_retrieval_integration.py
│   └── conftest.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml

frontend_book/
├── src/
│   ├── components/
│   │   ├── Chatbot/
│   │   │   ├── Chatbot.tsx       # Main chatbot component
│   │   │   ├── ChatMessage.tsx   # Individual message component
│   │   │   ├── ChatInput.tsx     # Input component with text selection support
│   │   │   └── ChatHistory.tsx   # Chat history display
│   │   └── ...
│   ├── theme/
│   │   └── MDXComponents.js      # Custom MDX components for text selection
│   └── pages/
└── docusaurus.config.js          # Docusaurus configuration with chatbot integration

# Existing project files
├── .env.example                  # Example environment variables
├── .gitignore
└── README.md
```

**Structure Decision**: Web application structure with separate backend (FastAPI) and frontend (Docusaurus React components) to maintain clear separation of concerns. Backend handles all RAG logic, embeddings, and LLM integration, while frontend provides the user interface and integrates with the existing Docusaurus book.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
