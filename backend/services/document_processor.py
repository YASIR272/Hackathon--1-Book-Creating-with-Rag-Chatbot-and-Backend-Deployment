import os
import re
from typing import List, Dict
from pathlib import Path
from bs4 import BeautifulSoup

class DocumentProcessor:
    def __init__(self, docs_path: str = "frontend_book/docs"):
        self.docs_path = Path(docs_path)

    def extract_text_from_md_files(self) -> List[Dict[str, str]]:
        """Extract text content from all MD/MDX files in the documentation"""
        documents = []

        # Find all markdown files in the docs directory
        for md_file in self.docs_path.rglob("*.md*"):  # This matches both .md and .mdx
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract title from the first heading
                title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
                title = title_match.group(1) if title_match else md_file.stem

                # Remove markdown headers and clean content
                # Keep only the content part, remove frontmatter if present
                cleaned_content = self._clean_markdown_content(content)

                # Split content into chunks
                chunks = self._split_content(cleaned_content)

                for i, chunk in enumerate(chunks):
                    documents.append({
                        "id": f"{md_file.name}_{i}",
                        "title": title,
                        "content": chunk,
                        "source": str(md_file.relative_to(self.docs_path)),
                        "url": self._get_page_url(md_file)
                    })

            except Exception as e:
                print(f"Error processing file {md_file}: {str(e)}")

        return documents

    def _clean_markdown_content(self, content: str) -> str:
        """Remove frontmatter and clean markdown content"""
        # Remove YAML frontmatter if present
        content = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL)

        # Remove markdown syntax but keep the text
        # Remove headers but keep the text
        content = re.sub(r'^#+\s+', '', content, flags=re.MULTILINE)
        # Remove bold/italic markers
        content = re.sub(r'\*{1,2}([^*]+)\*{1,2}', r'\1', content)
        # Remove links but keep link text
        content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', content)
        # Remove inline code markers
        content = re.sub(r'`([^`]+)`', r'\1', content)

        return content.strip()

    def _split_content(self, content: str, max_chunk_size: int = 1000, overlap: int = 100) -> List[str]:
        """Split content into overlapping chunks"""
        if len(content) <= max_chunk_size:
            return [content]

        chunks = []
        start = 0

        while start < len(content):
            end = start + max_chunk_size

            # If we're not at the end, try to break at a sentence boundary
            if end < len(content):
                # Look for a sentence boundary near the end
                sentence_break = content.rfind('. ', start + max_chunk_size - 200, start + max_chunk_size)
                if sentence_break != -1 and sentence_break > start + 500:  # Don't break too early
                    end = sentence_break + 1
                else:
                    # If no sentence boundary, look for a paragraph break
                    para_break = content.rfind('\n\n', start + max_chunk_size - 200, start + max_chunk_size)
                    if para_break != -1 and para_break > start + 500:
                        end = para_break

            chunks.append(content[start:end].strip())

            # Move start forward, with overlap
            start = end - overlap if end < len(content) else len(content)

            # Ensure we're not stuck in an infinite loop
            if start <= 0:
                break

        # Filter out empty chunks
        return [chunk for chunk in chunks if chunk.strip()]

    def _get_page_url(self, file_path: Path) -> str:
        """Generate a URL for the document based on its file path"""
        # Convert file path to URL path
        relative_path = file_path.relative_to(self.docs_path)
        url_path = str(relative_path).replace('.mdx', '').replace('.md', '').replace('\\', '/')

        # For Docusaurus, the URL structure might be different
        # This is a simplified version - you might need to adjust based on your actual URL structure
        return f"/docs/{url_path}"

    def process_all_documents(self) -> List[Dict[str, str]]:
        """Process all documents in the documentation directory"""
        return self.extract_text_from_md_files()

# Global instance
document_processor = DocumentProcessor()