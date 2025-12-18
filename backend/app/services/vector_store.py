"""
Qdrant vector store integration service for storing and searching document chunks.
Provides chunk storage and semantic search capabilities using Qdrant vector database.
"""
from typing import List, Dict, Any, Optional
from qdrant_client import AsyncQdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams, PointStruct
from app.core.config import settings


class VectorStoreService:
    """Service class for interacting with Qdrant vector database."""

    def __init__(self):
        if not settings.QDRANT_URL:
            raise ValueError("QDRANT_URL must be set in environment variables")
        
        # Initialize Qdrant client
        self.client = AsyncQdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY,
            # Additional params can be added as needed
        )
        self.collection_name = settings.QDRANT_COLLECTION_NAME
        self.vector_size = 1536  # For text-embedding-3-small model
        self.distance = Distance.COSINE

    async def initialize_collection(self):
        """
        Initialize the Qdrant collection if it doesn't exist.
        """
        try:
            # Check if collection exists
            collections = await self.client.get_collections()
            collection_exists = any(col.name == self.collection_name for col in collections.collections)
            
            if not collection_exists:
                # Create collection with specified vector parameters
                await self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=self.vector_size,
                        distance=self.distance
                    )
                )
                print(f"Created Qdrant collection: {self.collection_name}")
            else:
                print(f"Qdrant collection {self.collection_name} already exists")
                
        except Exception as e:
            print(f"Error initializing collection: {str(e)}")
            raise

    async def store_chunks(self, chunks: List[Dict[str, Any]]) -> bool:
        """
        Store document chunks in Qdrant vector store.
        Each chunk should have 'id', 'text', 'embedding', and 'metadata'.
        """
        if not chunks:
            return True
        
        try:
            points = []
            for chunk in chunks:
                # Prepare the payload (metadata) for Qdrant
                payload = {
                    "text": chunk["text"],
                    "chunk_id": chunk.get("id", ""),
                    "tokens": chunk.get("tokens", 0),
                    "metadata": chunk.get("metadata", {})
                }
                
                # Add any additional metadata fields directly to payload
                metadata = chunk.get("metadata", {})
                for key, value in metadata.items():
                    if key not in ["text", "chunk_id", "tokens"]:
                        payload[key] = value
                
                # Create a PointStruct for Qdrant
                point = PointStruct(
                    id=chunk["vector_id"],
                    vector=chunk["embedding"],
                    payload=payload
                )
                points.append(point)
            
            # Upload points to Qdrant
            await self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )
            
            return True
        except Exception as e:
            print(f"Error storing chunks in Qdrant: {str(e)}")
            return False

    async def search(self, query_vector: List[float], limit: int = 10, filters: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """
        Perform semantic search in Qdrant vector store.
        Returns list of matching chunks with their metadata.
        """
        try:
            search_filter = None
            if filters:
                # Convert filters to Qdrant format
                must_conditions = []
                for key, value in filters.items():
                    if isinstance(value, str):
                        must_conditions.append(
                            models.FieldCondition(
                                key=f"metadata.{key}",
                                match=models.MatchValue(value=value)
                            )
                        )
                    elif isinstance(value, (list, tuple)):
                        # For multiple possible values of the same field
                        should_conditions = []
                        for val in value:
                            should_conditions.append(
                                models.FieldCondition(
                                    key=f"metadata.{key}",
                                    match=models.MatchValue(value=val)
                                )
                            )
                        must_conditions.extend(should_conditions)
                
                if must_conditions:
                    search_filter = models.Filter(must=must_conditions)
            
            # Perform the search
            results = await self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit,
                query_filter=search_filter,
                with_payload=True,
                with_vectors=False
            )
            
            # Format results
            formatted_results = []
            for result in results:
                formatted_result = {
                    "id": result.id,
                    "text": result.payload.get("text", ""),
                    "metadata": result.payload.get("metadata", {}),
                    "score": result.score,
                    "chunk_id": result.payload.get("chunk_id", ""),
                    "tokens": result.payload.get("tokens", 0)
                }
                formatted_results.append(formatted_result)
            
            return formatted_results
        except Exception as e:
            print(f"Error searching in Qdrant: {str(e)}")
            return []

    async def delete_chunks_by_metadata(self, metadata_filters: Dict[str, Any]) -> bool:
        """
        Delete chunks from vector store based on metadata filters.
        """
        try:
            # Create filter for deletion
            must_conditions = []
            for key, value in metadata_filters.items():
                must_conditions.append(
                    models.FieldCondition(
                        key=f"metadata.{key}",
                        match=models.MatchValue(value=value)
                    )
                )
            
            search_filter = models.Filter(must=must_conditions)
            
            # Get points matching the filter
            points = await self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=search_filter,
                limit=10000  # Maximum to fetch in one go
            )
            
            # Extract IDs of points to delete
            point_ids = [point.id for point in points[0]]
            
            if point_ids:
                # Delete the points
                await self.client.delete(
                    collection_name=self.collection_name,
                    points_selector=models.PointIdsList(
                        points=point_ids
                    )
                )
            
            return True
        except Exception as e:
            print(f"Error deleting chunks from Qdrant: {str(e)}")
            return False

    async def get_chunk_by_id(self, chunk_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a specific chunk by its ID.
        """
        try:
            points = await self.client.retrieve(
                collection_name=self.collection_name,
                ids=[chunk_id],
                with_payload=True,
                with_vectors=False
            )
            
            if not points:
                return None
            
            point = points[0]
            return {
                "id": point.id,
                "text": point.payload.get("text", ""),
                "metadata": point.payload.get("metadata", {}),
                "chunk_id": point.payload.get("chunk_id", ""),
                "tokens": point.payload.get("tokens", 0)
            }
        except Exception as e:
            print(f"Error retrieving chunk from Qdrant: {str(e)}")
            return None

    async def count_chunks(self) -> int:
        """
        Get the total count of chunks in the collection.
        """
        try:
            count = await self.client.count(
                collection_name=self.collection_name
            )
            return count.count
        except Exception as e:
            print(f"Error counting chunks in Qdrant: {str(e)}")
            return 0

    async def clear_collection(self) -> bool:
        """
        Clear all points from the collection.
        Note: This is a destructive operation.
        """
        try:
            await self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.Filter()
            )
            return True
        except Exception as e:
            print(f"Error clearing collection in Qdrant: {str(e)}")
            return False


# Global instance for convenience
vector_store_service = VectorStoreService()