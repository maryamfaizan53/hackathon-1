"""
Database models base using SQLAlchemy declarative base.
All application models inherit from this base class.
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, DateTime
from datetime import datetime


class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy models in the application.
    Provides common functionality and ensures all models are properly registered.
    """
    pass


class TimestampMixin:
    """
    Mixin to add created_at and updated_at timestamps to models.
    """
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )


# Import all models here to ensure they are registered with the base
# This allows SQLAlchemy to recognize all models for migrations and relationships
def register_models():
    """
    Import all models to register them with the declarative base.
    This function ensures all models are loaded when the application starts.
    """
    try:
        from . import user  # User model for authentication
        from . import user_profile  # User profile for personalization
        from . import chapter_preference  # Chapter preferences for customization
        from . import translation  # Translation models for Urdu content
        from . import glossary  # Technical glossary for translation
        # Add more model imports as they are created
    except ImportError:
        # Models may not exist yet during early development
        pass


# Call register_models to ensure all models are registered
register_models()


__all__ = ["Base", "TimestampMixin"]
