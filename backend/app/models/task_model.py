"""
Task database model.

Defines the Task table structure and relationships.
"""

from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class Task(Base):
    """
    Task model representing user tasks.

    Attributes:
        id: Primary key
        title: Task title
        description: Task description
        is_completed: Whether the task has been completed
        user_id: Foreign key to User
        created_at: Task creation timestamp
        updated_at: Task update timestamp
        user: Relationship to User model
    """

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    is_completed = Column(Boolean, default=False, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationship - lazy loaded to avoid circular imports
    user = relationship("User", back_populates="tasks", lazy="select")

    def __repr__(self) -> str:
        """String representation of Task."""
        return f"<Task(id={self.id}, title={self.title}, user_id={self.user_id})>"