"""
Chatbot query service with context retrieval and response generation.
Uses OpenAI API for generating responses based on retrieved context from vector store.
"""
from typing import List, Dict, Any, Optional
from openai import AsyncOpenAI
from app.core.config import settings
from app.services.embeddings import embedding_service
from app.services.vector_store import vector_store_service
from app.services.citation import citation_service


class ChatService:
    """Service class for handling chatbot queries with RAG (Retrieval-Augmented Generation)."""

    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY must be set in environment variables")

        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL  # Default to gpt-4o from config

    async def get_context_for_query(self, query: str, limit: int = 5, filters: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """
        Retrieve relevant context for a query from the vector store.
        """
        # Generate embedding for the query
        query_embedding = await embedding_service.generate_embedding(query)

        # Search for relevant chunks in vector store
        search_results = await vector_store_service.search(
            query_vector=query_embedding,
            limit=limit,
            filters=filters
        )

        return search_results

    async def generate_response(self, query: str, context_chunks: List[Dict[str, Any]],
                                user_context: Optional[Dict] = None, selected_text: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate a response to the query using the provided context chunks.
        Implements graceful degradation for insufficient context scenarios (FR-BS-006).
        """
        # Build the full context for the LLM
        context_str = ""

        # If there's selected text context (for selection-based Q&A), prioritize it
        if selected_text:
            context_str += f"Selected text context:\n{selected_text}\n\n"

        # Add retrieved context chunks
        if context_chunks:
            context_str += "Relevant course content:\n"
            for i, chunk in enumerate(context_chunks):
                context_str += f"Source {i+1}: {chunk['text']}\n\n"
        else:
            # If no context is available, handle gracefully (task T106 - FR-BS-006)
            context_str += (
                "No relevant course content found in the knowledge base. "
                "Please note that the following response is based on general knowledge "
                "and may not align with the specific content of this course.\n\n"
            )

        # Build the full prompt for the LLM
        system_message = {
            "role": "system",
            "content": (
                "You are an AI assistant for the Physical AI & Humanoid Robotics Course Platform. "
                "Your role is to answer questions about course content based on the provided context. "
                "Always maintain academic accuracy and cite sources when possible using the format "
                "[Chapter X, Section Y] when content is provided. "
                "If no course context is available, acknowledge this limitation, "
                "provide a general response based on your knowledge, and suggest that the user "
                "consult the course materials or ask more specific questions."
            )
        }

        # Include user context if available (for personalization)
        if user_context:
            user_expertise = user_context.get("software_experience", "intermediate")
            user_hardware = user_context.get("hardware_access", "no_hardware")

            system_message["content"] += (
                f"\nAdditional user context:\n"
                f"- Software experience level: {user_expertise}\n"
                f"- Hardware access: {user_hardware}\n"
                f"Please adapt your responses to match the user's experience level and hardware access."
            )

        # Create the user message with context
        user_message = {
            "role": "user",
            "content": f"Context:\n{context_str}\n\nQuestion: {query}"
        }

        try:
            # Call the OpenAI API to generate a response
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[system_message, user_message],
                temperature=0.7,
                max_tokens=1000,
                top_p=1,
                frequency_penalty=0,
                presence_penalty=0
            )

            # Extract the generated text
            generated_text = response.choices[0].message.content

            # Generate citations for the context chunks used
            citations = []
            if context_chunks:
                for chunk in context_chunks:
                    citation = self.citation_service.format_citation(chunk)
                    citations.append(citation)
            else:
                # When no context is available, add a special citation indicating this
                citations.append("No specific course content found - response based on general knowledge")

            return {
                "response": generated_text,
                "citations": citations,
                "context_chunks": context_chunks,
                "has_context": bool(context_chunks)
            }
        except Exception as e:
            print(f"Error generating chat response: {str(e)}")
            raise

    async def query(self, query: str, user_context: Optional[Dict] = None,
                    selected_text: Optional[str] = None, filters: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Main query method: retrieves context and generates response.
        """
        # Get relevant context for the query
        context_chunks = await self.get_context_for_query(query, filters=filters)

        # Generate response using the context
        response_data = await self.generate_response(query, context_chunks, user_context, selected_text)

        return response_data


# Global instance for convenience
chat_service = ChatService()