"""
Base database model.

Provides common base class for all SQLAlchemy models.
"""

from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()