"""
Simple test script to verify the RAG backend services work together.
This tests the core functionality of the ingestion, embedding, vector store,
and chat services working together.
"""
import asyncio
import os
from pathlib import Path

from app.services.ingestion import document_ingestion_service
from app.services.embeddings import embedding_service
from app.services.vector_store import vector_store_service
from app.services.chat_service import chat_service


async def test_rag_backend():
    """
    Test the complete RAG backend pipeline:
    1. Ingest sample content
    2. Generate embeddings
    3. Store in vector database
    4. Query the chatbot
    """
    print("Testing RAG Backend Services...")
    
    # Test 1: Initialize vector store collection
    print("\n1. Initializing vector store collection...")
    await vector_store_service.initialize_collection()
    print("✓ Collection initialized")
    
    # Test 2: Create sample content to simulate a course chapter
    print("\n2. Creating sample course content...")
    sample_content = """
# Introduction to Physical AI

Physical AI is an emerging field that combines artificial intelligence with physical systems.
This includes robotics, embodied agents, and systems that interact with the real world.

## Key Concepts

Embodiment refers to the idea that intelligence emerges from the interaction between 
an agent and its physical environment. This is crucial for developing robots that can 
operate effectively in real-world scenarios.

## Sensor Modalities

Robots use various sensors to perceive their environment:
- Cameras for visual input
- LIDAR for distance measurement
- IMU for orientation and acceleration
- Force/torque sensors for interaction

## Control Paradigms

Modern robotics employs several control approaches:
- Classical control theory
- Learning-based control
- Hybrid approaches combining both
    """
    
    # Simulate saving this content to a temporary file for ingestion
    temp_file = "temp_sample_chapter.md"
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(sample_content)
    
    print("✓ Sample content created")
    
    # Test 3: Ingest the document
    print("\n3. Ingesting document...")
    chunks = await document_ingestion_service.ingest_document(temp_file)
    print(f"✓ Document ingested into {len(chunks)} chunks")
    
    # Display info about the first few chunks
    for i, chunk in enumerate(chunks[:2]):
        print(f"  Chunk {i+1}: {chunk['tokens']} tokens, id: {chunk['id']}")
    
    # Test 4: Generate embeddings
    print("\n4. Generating embeddings...")
    chunks_with_embeddings = await embedding_service.generate_chunk_embeddings(chunks)
    print(f"✓ Embeddings generated for {len(chunks_with_embeddings)} chunks")
    
    # Test 5: Store in vector database
    print("\n5. Storing chunks in vector database...")
    success = await vector_store_service.store_chunks(chunks_with_embeddings)
    if success:
        print("✓ Chunks stored successfully")
    else:
        print("✗ Failed to store chunks")
        return
    
    # Test 6: Verify storage
    print("\n6. Verifying storage...")
    count = await vector_store_service.count_chunks()
    print(f"✓ Total chunks in database: {count}")
    
    # Test 7: Query the chatbot
    print("\n7. Testing chatbot query...")
    query = "What is Physical AI?"
    response_data = await chat_service.query(query)
    
    print(f"✓ Query processed: '{query}'")
    print(f"Response: {response_data['response'][:200]}...")
    print(f"Citations: {response_data['citations']}")
    print(f"Has context: {response_data['has_context']}")
    
    # Test 8: Clean up temporary file
    if os.path.exists(temp_file):
        os.remove(temp_file)
        print("\n8. Cleaned up temporary file")
    
    print("\n✓ All RAG Backend tests completed successfully!")


if __name__ == "__main__":
    asyncio.run(test_rag_backend())