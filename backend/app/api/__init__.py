"""
API router structure for the Physical AI & Humanoid Robotics Course Platform.
Centralized router registration for all API endpoints.
"""
from fastapi import APIRouter


# Create main API router with version prefix
api_router = APIRouter(prefix="/api/v1")


# Import and include domain-specific routers
# These will be implemented in later phases as per user stories
# For now, we define the structure and will implement the actual routers later

try:
    # Authentication router (User Story 2)
    from .auth import router as auth_router
    api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
except ImportError:
    # Router not implemented yet
    pass

try:
    # Profile management router (User Story 2)
    from .profile import router as profile_router
    api_router.include_router(profile_router, prefix="/profile", tags=["User Profile"])
except ImportError:
    # Router not implemented yet
    pass

try:
    # Chatbot and RAG router (User Story 1)
    from .chat import router as chat_router
    api_router.include_router(chat_router, prefix="/chat", tags=["Chatbot & RAG"])
except ImportError:
    # Router not implemented yet
    pass

try:
    # Chapter preferences router (User Story 3)
    from .chapter_preferences import router as chapter_pref_router
    api_router.include_router(chapter_pref_router, prefix="/chapters", tags=["Chapter Preferences"])
except ImportError:
    # Router not implemented yet
    pass

try:
    # Translation router (User Story 4)
    from .translation import router as translation_router
    api_router.include_router(translation_router, prefix="/translation", tags=["Translation"])
except ImportError:
    # Router not implemented yet
    pass


__all__ = ["api_router"]
