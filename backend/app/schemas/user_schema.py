"""
Pydantic schemas for User model.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Base user schema."""
    email: EmailStr
    role: str = "user"


class UserCreate(UserBase):
    """Schema for creating users."""
    email: EmailStr
    password: str = Field(min_length=6, max_length=72, description="User password")


class UserUpdate(BaseModel):
    """Schema for updating users."""
    email: Optional[EmailStr] = None
    password: Optional[str] = None


class UserInDBBase(UserBase):
    """User data returned from database."""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class User(UserInDBBase):
    """User response schema."""
    pass


class UserInDB(UserInDBBase):
    """User with hashed password."""
    hashed_password: str