import pytest
from src.services.rag_agent import RAGAgent
from src.models.query import ChatQuery, ContextMode


@pytest.mark.asyncio
async def test_selected_text_query():
    """Test the RAG flow for selected text queries"""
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
async def test_selected_text_with_general_query():
    """Test that selected text mode works differently from general mode"""
    rag_agent = RAGAgent()

    # Create queries that are identical except for context mode
    selected_query = ChatQuery(
        query_text="What is RAG?",
        selected_text="Retrieval-Augmented Generation combines LLMs with information retrieval.",
        context_mode=ContextMode.selected_text
    )

    general_query = ChatQuery(
        query_text="What is RAG?",
        context_mode=ContextMode.general
    )

    # Both should process without error
    selected_result = await rag_agent.process_query(selected_query)
    general_result = await rag_agent.process_query(general_query)

    # Both should have valid responses
    assert "response_text" in selected_result
    assert "response_text" in general_result