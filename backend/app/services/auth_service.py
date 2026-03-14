"""
Authentication service.

Handles user authentication business logic.
"""

from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app import schemas
from app.core.security import get_password_hash, verify_password
from app.models.user_model import User
from app.repositories.user_repo import user_repo
from app.utils.sanitizer import sanitize_text


class AuthService:
    """Service for authentication operations."""

    async def create_user(
        self, db: AsyncSession, *, user_in: schemas.UserCreate
    ) -> User:
        """
        Create a new user.

        Args:
            db: Database session
            user_in: User creation data

        Returns:
            User: Created user instance
        """
        hashed_password = get_password_hash(user_in.password)
        user_data = user_in.model_dump()

        # sanitize email
        user_data["email"] = sanitize_text(user_data["email"])

        user_data.pop("password")
        user_data["hashed_password"] = hashed_password

        user = User(**user_data)
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    async def authenticate_user(
        self, db: AsyncSession, *, email: str, password: str
    ) -> Optional[User]:
        """
        Authenticate user with email and password.

        Args:
            db: Database session
            email: User email
            password: User password

        Returns:
            Optional[User]: User instance if authenticated, None otherwise
        """
        email = sanitize_text(email)
        user = await user_repo.get_by_email(db, email=email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    async def update_user(
        self, db: AsyncSession, *, user: User, user_in: schemas.UserUpdate
    ) -> User:
        """
        Update user information.

        Args:
            db: Database session
            user: User instance to update
            user_in: Update data

        Returns:
            User: Updated user instance
        """
        update_data = user_in.model_dump(exclude_unset=True)
        if "password" in update_data:
            hashed_password = get_password_hash(update_data.pop("password"))
            update_data["hashed_password"] = hashed_password

        for field, value in update_data.items():

            if field == "email" and value:
                value = sanitize_text(value)

            setattr(user, field, value)

        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user


# Create service instance
auth_service = AuthService()