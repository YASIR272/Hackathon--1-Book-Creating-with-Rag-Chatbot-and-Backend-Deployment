import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our services
from backend.services.document_processor import document_processor
from backend.services.embedding import embedding_service

def test_end_to_end():
    print("Testing end-to-end RAG chatbot functionality...")

    # Test 1: Process documents
    print("\n1. Processing documentation...")
    try:
        documents = document_processor.process_all_documents()
        print(f"✓ Processed {len(documents)} document chunks")
        if documents:
            print(f"   First document: {documents[0]['title'][:50]}...")
    except Exception as e:
        print(f"✗ Error processing documents: {e}")
        return

    # Test 2: Test embedding generation
    print("\n2. Testing embedding generation...")
    try:
        test_text = "This is a test document for embedding."
        embedding = embedding_service.generate_embedding(test_text)
        print(f"✓ Generated embedding with {len(embedding)} dimensions")
    except Exception as e:
        print(f"✗ Error generating embedding: {e}")
        return

    # Test 3: Test embedding for multiple texts
    print("\n3. Testing batch embedding generation...")
    try:
        test_texts = ["First test text", "Second test text", "Third test text"]
        embeddings = embedding_service.generate_embeddings(test_texts)
        print(f"✓ Generated {len(embeddings)} embeddings for {len(test_texts)} texts")
    except Exception as e:
        print(f"✗ Error generating batch embeddings: {e}")
        return

    # Test 4: Test Qdrant connection (if available)
    print("\n4. Testing vector database connection...")
    try:
        from backend.services.vector_db import vector_db
        if vector_db.client:
            count = vector_db.get_points_count()
            print(f"✓ Connected to Qdrant, current point count: {count}")
        else:
            print("⚠ Qdrant not connected (expected if no credentials provided)")
    except Exception as e:
        print(f"⚠ Qdrant connection failed (expected if no credentials provided): {e}")

    # Test 5: Test document content extraction
    print("\n5. Testing document content extraction...")
    try:
        if documents:
            sample_doc = documents[0]
            print(f"✓ Extracted content from: {sample_doc['title']}")
            print(f"   Content length: {len(sample_doc['content'])} characters")
            print(f"   Source: {sample_doc['source']}")
    except Exception as e:
        print(f"✗ Error extracting document content: {e}")
        return

    print("\n✓ All available end-to-end tests passed!")
    print("\nTo fully test the system with Qdrant:")
    print("1. Set up QDRANT_URL and QDRANT_API_KEY in environment variables")
    print("2. Start the backend with: cd backend && uvicorn main:app --reload")
    print("3. Start the frontend: cd frontend_book && npm run start")
    print("4. Visit the documentation site and use the chatbot")

if __name__ == "__main__":
    test_end_to_end()