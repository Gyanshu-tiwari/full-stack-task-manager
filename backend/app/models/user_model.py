"""
User database model.

Defines the User table structure and relationships.
"""

from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class User(Base):
    """
    User model representing application users.

    Attributes:
        id: Primary key
        email: User email (unique)
        hashed_password: Bcrypt hashed password
        role: User role (user or admin)
        created_at: Account creation timestamp
        tasks: Relationship to Task objects
    """

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="user", nullable=False)  # "user" or "admin"
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationship - lazy loaded to avoid circular imports
    tasks = relationship("Task", back_populates="user", lazy="select")

    def __repr__(self) -> str:
        """String representation of User."""
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"