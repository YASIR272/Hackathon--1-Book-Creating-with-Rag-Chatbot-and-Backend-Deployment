#!/usr/bin/env python3
"""
Script to load the actual book data from frontend docs into the Qdrant vector database
"""
import asyncio
import os
import sys
from pathlib import Path
import re

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Load environment variables
from dotenv import load_dotenv
load_dotenv('backend/.env')

from src.services.document_loader import DocumentLoader


def extract_content_from_md(file_path):
    """Extract content from markdown file, removing frontmatter if present"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove frontmatter if present (lines between ---)
    lines = content.split('\n')
    if lines and lines[0].strip() == '---':
        # Find the closing ---
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                # Return content after the closing ---
                return '\n'.join(lines[i+1:]).strip()

    return content.strip()


def chunk_text(text, max_chunk_size=1000, overlap=100):
    """Split text into overlapping chunks"""
    if len(text) <= max_chunk_size:
        return [text]

    chunks = []
    start = 0

    while start < len(text):
        end = start + max_chunk_size

        # If we're at the end, take the remaining text
        if end >= len(text):
            chunks.append(text[start:])
            break

        # Find a good break point (try to break at sentence or paragraph)
        break_point = end
        for bp in range(end, start, -1):
            if text[bp] in ['.', '!', '?', '\n', ';'] and bp - start > max_chunk_size // 2:
                break_point = bp + 1
                break

        chunks.append(text[start:break_point])
        start = break_point - overlap

    return chunks


def get_section_title_from_content(content, file_path):
    """Extract a meaningful section title from the content or file path"""
    lines = content.split('\n')

    # Look for the first heading (starts with #)
    for line in lines:
        if line.strip().startswith('#'):
            # Remove the # and any extra spaces
            title = line.strip().lstrip('#').strip()
            return title

    # If no heading found, use the file name
    return Path(file_path).stem.replace('_', ' ').replace('-', ' ').title()


async def load_book_data():
    """Load all book data from frontend docs into the vector database"""
    print("Loading book data from frontend docs into vector database...")

    # Initialize the document loader
    loader = DocumentLoader()

    # Find all markdown files in the frontend docs directory
    docs_dir = Path("frontend_book/docs")
    md_files = list(docs_dir.rglob("*.md"))

    print(f"Found {len(md_files)} markdown files to load")

    # Prepare documents for loading
    documents = []

    for md_file in md_files:
        try:
            # Extract content from the markdown file
            content = extract_content_from_md(md_file)

            # Skip empty files
            if not content.strip():
                continue

            # Get a meaningful section title
            section_title = get_section_title_from_content(content, md_file)

            # Create chunks from the content to handle large files
            chunks = chunk_text(content)

            for i, chunk in enumerate(chunks):
                documents.append({
                    "content": chunk,
                    "source_path": str(md_file.relative_to("frontend_book")),
                    "section_title": f"{section_title} - Chunk {i+1}" if len(chunks) > 1 else section_title
                })

        except Exception as e:
            print(f"Error processing {md_file}: {str(e)}")
            continue

    print(f"Prepared {len(documents)} document chunks for loading")

    if documents:
        # Load documents into the vector database
        await loader.load_documents(documents)
        print("Successfully loaded book data into the vector database!")
    else:
        print("No documents were found to load.")


if __name__ == "__main__":
    asyncio.run(load_book_data())