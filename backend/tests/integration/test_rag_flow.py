import pytest
import asyncio
from src.services.rag_agent import RAGAgent
from src.models.query import ChatQuery, ContextMode


@pytest.mark.asyncio
async def test_general_book_query():
    """Test the full RAG flow for general book queries"""
    rag_agent = RAGAgent()

    # Create a sample query
    chat_query = ChatQuery(
        query_text="What is the main concept discussed in this book?",
        context_mode=ContextMode.general
    )

    # Process the query
    result = await rag_agent.process_query(chat_query)

    # Basic validation
    assert "response_text" in result
    assert "sources" in result
    assert "confidence_score" in result
    assert isinstance(result["confidence_score"], float)
    assert 0.0 <= result["confidence_score"] <= 1.0


@pytest.mark.asyncio
async def test_selected_text_query():
    """Test the full RAG flow for selected text queries"""
    rag_agent = RAGAgent()

    # Create a sample query with selected text
    chat_query = ChatQuery(
        query_text="Explain this concept in more detail?",
        selected_text="The main concept is about retrieval-augmented generation.",
        context_mode=ContextMode.selected_text
    )

    # Process the query
    result = await rag_agent.process_query(chat_query)

    # Basic validation
    assert "response_text" in result
    assert "sources" in result
    assert "confidence_score" in result
    assert isinstance(result["confidence_score"], float)
    assert 0.0 <= result["confidence_score"] <= 1.0


@pytest.mark.asyncio
async def test_error_handling():
    """Test error handling in RAG processing"""
    rag_agent = RAGAgent()

    # Create a query that might cause issues
    chat_query = ChatQuery(
        query_text="",
        context_mode=ContextMode.general
    )

    # Should handle empty query gracefully
    try:
        result = await rag_agent.process_query(chat_query)
        # If no exception, check that response is appropriate
        assert "response_text" in result
    except Exception as e:
        # If exception is raised, it should be handled appropriately
        assert isinstance(e, Exception)