"""
Embedding generation service using OpenAI's text-embedding-3-small model.
Provides methods to generate embeddings for text chunks from course content.
"""
from typing import List, Dict, Any, Optional
import asyncio
from openai import AsyncOpenAI
from app.core.config import settings


class EmbeddingService:
    """Service class for generating text embeddings using OpenAI API."""

    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY must be set in environment variables")
        
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "text-embedding-3-small"  # As specified in the task
        self.dimensions = 1536  # Default dimensions for text-embedding-3-small

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate a single embedding for the provided text.
        """
        try:
            response = await self.client.embeddings.create(
                input=text,
                model=self.model,
                dimensions=self.dimensions  # Use default dimensions for text-embedding-3-small
            )
            return response.data[0].embedding
        except Exception as e:
            print(f"Error generating embedding: {str(e)}")
            raise

    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts in a single batch request.
        """
        if not texts:
            return []
        
        try:
            # OpenAI API has a limit on batch size, so we need to handle large batches
            batch_size = 2048  # Conservative limit to stay within API constraints
            all_embeddings = []
            
            for i in range(0, len(texts), batch_size):
                batch = texts[i:i + batch_size]
                response = await self.client.embeddings.create(
                    input=batch,
                    model=self.model,
                    dimensions=self.dimensions
                )
                
                batch_embeddings = [item.embedding for item in response.data]
                all_embeddings.extend(batch_embeddings)
            
            return all_embeddings
        except Exception as e:
            print(f"Error generating embeddings: {str(e)}")
            raise

    async def generate_chunk_embeddings(self, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate embeddings for a list of text chunks and return with original metadata.
        """
        if not chunks:
            return []
        
        # Extract text from each chunk
        texts = [chunk["text"] for chunk in chunks]
        
        # Generate embeddings for all texts
        embeddings = await self.generate_embeddings(texts)
        
        # Combine chunks with their embeddings
        result = []
        for i, chunk in enumerate(chunks):
            enriched_chunk = {
                **chunk,  # Include all original chunk data
                "embedding": embeddings[i],
                "vector_id": chunk.get("id", f"chunk_{i}")
            }
            result.append(enriched_chunk)
        
        return result

    async def get_embedding_dimensions(self) -> int:
        """
        Return the dimension of the embeddings produced by this model.
        """
        return self.dimensions


# Global instance for convenience
embedding_service = EmbeddingService()