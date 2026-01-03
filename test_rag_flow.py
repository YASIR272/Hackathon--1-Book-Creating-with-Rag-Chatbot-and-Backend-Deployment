"""
Test script to validate the full RAG flow with real book content
"""
import asyncio
import os
from dotenv import load_dotenv

# Add backend to path so we can import modules
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from src.services.document_loader import DocumentLoader
from src.services.rag_agent import RAGAgent
from src.models.query import ChatQuery, ContextMode

# Load environment variables
load_dotenv()

async def test_rag_flow():
    """Test the full RAG flow with sample book content"""
    print("Testing RAG flow with sample book content...")

    # Sample book content to load
    sample_documents = [
        {
            "content": "Retrieval-Augmented Generation (RAG) is a technique that combines the power of large language models with the precision of information retrieval. It allows models to access external knowledge sources during generation.",
            "source_path": "/docs/intro.md",
            "section_title": "Introduction to RAG"
        },
        {
            "content": "The RAG pipeline consists of three main components: 1) A retriever that finds relevant documents, 2) A generator that creates responses based on the retrieved documents, and 3) A mechanism to combine retrieval and generation.",
            "source_path": "/docs/pipeline.md",
            "section_title": "RAG Pipeline Components"
        },
        {
            "content": "Vector databases like Qdrant store document embeddings and enable fast similarity search. These embeddings represent the semantic meaning of text in a high-dimensional vector space.",
            "source_path": "/docs/vector_databases.md",
            "section_title": "Vector Databases"
        },
        {
            "content": "OpenRouter provides an API for accessing various large language models. It supports models from different providers through a unified interface.",
            "source_path": "/docs/openrouter.md",
            "section_title": "OpenRouter API"
        }
    ]

    # Load documents into the vector database
    print("Loading sample documents into vector database...")
    loader = DocumentLoader()
    await loader.load_documents(sample_documents)
    print("Documents loaded successfully!")

    # Test general query
    print("\nTesting general query...")
    rag_agent = RAGAgent()

    general_query = ChatQuery(
        query_text="What is Retrieval-Augmented Generation?",
        context_mode=ContextMode.general
    )

    result = await rag_agent.process_query(general_query)
    print(f"Response: {result['response_text']}")
    print(f"Sources: {result['sources']}")
    print(f"Confidence: {result['confidence_score']}")

    # Test selected text query
    print("\nTesting selected text query...")
    selected_text = "Retrieval-Augmented Generation (RAG) is a technique that combines the power of large language models with the precision of information retrieval."

    selected_query = ChatQuery(
        query_text="Explain this concept in more detail?",
        selected_text=selected_text,
        context_mode=ContextMode.selected_text
    )

    result = await rag_agent.process_query(selected_query)
    print(f"Response: {result['response_text']}")
    print(f"Sources: {result['sources']}")
    print(f"Confidence: {result['confidence_score']}")

    print("\nRAG flow test completed successfully!")


if __name__ == "__main__":
    asyncio.run(test_rag_flow())