"""
Pydantic schemas for Task model.

Defines request/response models for task-related operations.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TaskBase(BaseModel):
    """Base task schema with common fields."""
    title: str
    description: Optional[str] = None
    is_completed: bool = False


class TaskCreate(TaskBase):
    """Schema for task creation requests."""
    pass


class TaskUpdate(BaseModel):
    """Schema for task update requests (all fields optional)."""
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


class TaskInDBBase(TaskBase):
    """Base schema for task data from database."""
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic configuration."""
        from_attributes = True


class Task(TaskInDBBase):
    """Schema for task responses."""
    pass


class TaskInDB(TaskInDBBase):
    """Schema for task data (internal use)."""
    pass