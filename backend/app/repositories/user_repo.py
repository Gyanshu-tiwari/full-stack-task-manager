"""
User repository.

Handles database operations for User model.
"""

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user_model import User


class UserRepository:
    """Repository for User database operations."""

    async def get(self, db: AsyncSession, *, id: int) -> Optional[User]:
        """
        Get user by ID.

        Args:
            db: Database session
            id: User ID

        Returns:
            Optional[User]: User instance if found
        """
        result = await db.execute(select(User).where(User.id == id))
        return result.scalars().first()

    async def get_by_email(self, db: AsyncSession, *, email: str) -> Optional[User]:
        """
        Get user by email.

        Args:
            db: Database session
            email: User email

        Returns:
            Optional[User]: User instance if found
        """
        result = await db.execute(select(User).where(User.email == email))
        return result.scalars().first()

    async def get_multi(
        self, db: AsyncSession, *, skip: int = 0, limit: int = 100
    ) -> List[User]:
        """
        Get multiple users with pagination.

        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List[User]: List of user instances
        """
        result = await db.execute(select(User).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, *, obj_in: User) -> User:
        """
        Create a new user.

        Args:
            db: Database session
            obj_in: User instance to create

        Returns:
            User: Created user instance
        """
        db.add(obj_in)
        await db.commit()
        await db.refresh(obj_in)
        return obj_in

    async def remove(self, db: AsyncSession, *, id: int) -> Optional[User]:
        """
        Remove user by ID.

        Args:
            db: Database session
            id: User ID

        Returns:
            Optional[User]: Removed user instance if found
        """
        result = await db.execute(select(User).where(User.id == id))
        user = result.scalars().first()
        if user:
            await db.delete(user)
            await db.commit()
            await db.refresh(user)
        return user


# Create repository instance
user_repo = UserRepository()