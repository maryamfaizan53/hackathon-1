"""
Document ingestion pipeline for converting Markdown chapters into semantic chunks.
Converts Markdown chapters into chunks of 500 tokens as per constitutional mandate.
"""
import asyncio
import hashlib
import os
from pathlib import Path
from typing import List, Dict, Any, Optional

import tiktoken
from app.core.config import settings


class DocumentIngestionService:
    """Service class for ingesting and processing Markdown documents."""

    def __init__(self):
        # Using cl100k_base encoding which is suitable for most models including gpt-4 and text-embedding-3-small
        self.encoding = tiktoken.get_encoding("cl100k_base")
        
    def count_tokens(self, text: str) -> int:
        """Count the number of tokens in a text string."""
        return len(self.encoding.encode(text))
    
    def chunk_text(self, text: str, max_tokens: int = None) -> List[Dict[str, Any]]:
        """
        Split text into chunks of approximately max_tokens.
        Returns list of chunks with metadata.
        """
        if max_tokens is None:
            max_tokens = settings.CHUNK_SIZE
            
        # Split by paragraphs first to maintain context
        paragraphs = text.split("\n\n")
        chunks = []
        current_chunk = ""
        current_tokens = 0
        
        for paragraph in paragraphs:
            paragraph_tokens = self.count_tokens(paragraph)
            
            # If a single paragraph is too large, split it further
            if paragraph_tokens > max_tokens:
                # Split the large paragraph into sentences
                sentences = self._split_paragraph(paragraph, max_tokens)
                for sentence in sentences:
                    sentence_tokens = self.count_tokens(sentence)
                    
                    if current_tokens + sentence_tokens > max_tokens and current_chunk:
                        # Save the current chunk and start a new one
                        chunks.append({
                            "text": current_chunk.strip(),
                            "tokens": current_tokens
                        })
                        current_chunk = sentence
                        current_tokens = sentence_tokens
                    elif current_tokens + sentence_tokens <= max_tokens:
                        # Add to current chunk
                        if current_chunk:
                            current_chunk += "\n\n" + sentence
                        else:
                            current_chunk = sentence
                        current_tokens += sentence_tokens
                    else:
                        # Start new chunk
                        chunks.append({
                            "text": current_chunk.strip(),
                            "tokens": current_tokens
                        })
                        current_chunk = sentence
                        current_tokens = sentence_tokens
            else:
                # Check if adding this paragraph exceeds the token limit
                if current_tokens + paragraph_tokens > max_tokens and current_chunk:
                    # Save the current chunk and start a new one
                    chunks.append({
                        "text": current_chunk.strip(),
                        "tokens": current_tokens
                    })
                    current_chunk = paragraph
                    current_tokens = paragraph_tokens
                elif current_tokens + paragraph_tokens <= max_tokens:
                    # Add to current chunk
                    if current_chunk:
                        current_chunk += "\n\n" + paragraph
                    else:
                        current_chunk = paragraph
                    current_tokens += paragraph_tokens
                else:
                    # Start new chunk
                    if current_chunk:  # Save previous chunk if exists
                        chunks.append({
                            "text": current_chunk.strip(),
                            "tokens": current_tokens
                        })
                    current_chunk = paragraph
                    current_tokens = paragraph_tokens
        
        # Add the last chunk if it exists
        if current_chunk:
            chunks.append({
                "text": current_chunk.strip(),
                "tokens": current_tokens
            })
        
        return chunks
    
    def _split_paragraph(self, paragraph: str, max_tokens: int) -> List[str]:
        """Split a paragraph into smaller pieces based on sentences."""
        import re
        # Split by sentence endings
        sentences = re.split(r'[.!?]+\s+', paragraph)
        
        if len(sentences) <= 1:
            # If no good sentence breaks, fall back to character-based chunking
            return self._char_chunk(paragraph, max_tokens)
        
        chunks = []
        current_chunk = ""
        current_tokens = 0
        
        for sentence in sentences:
            sentence_with_punct = sentence + ". "  # Add back punctuation for proper tokenization
            sentence_tokens = self.count_tokens(sentence_with_punct)
            
            if sentence_tokens > max_tokens:
                # If even a sentence is too long, fall back to character-based chunking
                sub_chunks = self._char_chunk(sentence, max_tokens)
                chunks.extend(sub_chunks)
                continue
                
            if current_tokens + sentence_tokens > max_tokens and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = sentence_with_punct
                current_tokens = sentence_tokens
            elif current_tokens + sentence_tokens <= max_tokens:
                if current_chunk:
                    current_chunk += sentence_with_punct
                else:
                    current_chunk = sentence_with_punct
                current_tokens += sentence_tokens
            else:
                if current_chunk:  # Save previous chunk if exists
                    chunks.append(current_chunk.strip())
                current_chunk = sentence_with_punct
                current_tokens = sentence_tokens
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def _char_chunk(self, text: str, max_tokens: int) -> List[str]:
        """Fallback method to chunk text by character if sentence chunking fails."""
        if self.count_tokens(text) <= max_tokens:
            return [text]
        
        # Calculate approximate characters per token (rough estimate: 4 chars per token)
        chars_per_chunk = max_tokens * 4
        chunks = []
        
        for i in range(0, len(text), chars_per_chunk):
            chunk = text[i:i + chars_per_chunk]
            chunks.append(chunk)
        
        return chunks

    def extract_chapter_metadata(self, content: str, filepath: str) -> Dict[str, Any]:
        """Extract metadata from the Markdown file."""
        metadata = {
            "filepath": filepath,
            "hash": hashlib.md5(content.encode()).hexdigest(),
        }
        
        # Extract title from first H1 heading if present
        lines = content.split('\n')
        for line in lines:
            if line.startswith('# '):
                metadata['title'] = line[2:].strip()
                break
        
        # Try to infer module and chapter from the file path
        path_parts = Path(filepath).parts
        for i, part in enumerate(path_parts):
            if 'module' in part.lower():
                metadata['module'] = part
                break
        
        # Look for chapter number in filename
        filename = Path(filepath).stem
        import re
        chapter_match = re.search(r'(\d+(?:-\d+)*)', filename)
        if chapter_match:
            metadata['chapter_number'] = chapter_match.group(1)
        
        return metadata

    async def ingest_document(self, filepath: str) -> List[Dict[str, Any]]:
        """
        Main ingestion method: reads a markdown file, chunks it, and returns processed chunks.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Document not found: {filepath}")
        
        # Read the file content
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract metadata from the document
        metadata = self.extract_chapter_metadata(content, filepath)
        
        # Chunk the content
        chunks = self.chunk_text(content)
        
        # Prepare the result with metadata
        result = []
        for i, chunk in enumerate(chunks):
            chunk_data = {
                "id": f"{metadata['hash']}_{i}",
                "text": chunk["text"],
                "tokens": chunk["tokens"],
                "metadata": {
                    **metadata,
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
            }
            result.append(chunk_data)
        
        return result

    async def ingest_directory(self, directory_path: str, recursive: bool = True) -> List[Dict[str, Any]]:
        """
        Ingest all markdown files in a directory.
        """
        directory = Path(directory_path)
        if not directory.exists():
            raise FileNotFoundError(f"Directory not found: {directory_path}")
        
        markdown_files = []
        if recursive:
            markdown_files = list(directory.rglob("*.md"))
        else:
            markdown_files = list(directory.glob("*.md"))
        
        all_chunks = []
        for md_file in markdown_files:
            try:
                chunks = await self.ingest_document(str(md_file))
                all_chunks.extend(chunks)
            except Exception as e:
                print(f"Error ingesting {md_file}: {str(e)}")
                continue
        
        return all_chunks


# Global instance for convenience
document_ingestion_service = DocumentIngestionService()