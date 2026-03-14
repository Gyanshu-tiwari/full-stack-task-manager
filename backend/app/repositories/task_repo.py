"""
Task repository.

Handles database operations for Task model.
"""

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task_model import Task


class TaskRepository:
    """Repository for Task database operations."""

    async def get(self, db: AsyncSession, *, id: int) -> Optional[Task]:
        """
        Get task by ID.

        Args:
            db: Database session
            id: Task ID

        Returns:
            Optional[Task]: Task instance if found
        """
        result = await db.execute(select(Task).where(Task.id == id))
        return result.scalars().first()

    async def get_user_tasks(
        self, db: AsyncSession, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Get tasks for a specific user with pagination.

        Args:
            db: Database session
            user_id: User ID
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List[Task]: List of task instances
        """
        result = await db.execute(
            select(Task)
            .where(Task.user_id == user_id)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def get_multi(
        self, db: AsyncSession, *, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Get multiple tasks with pagination.

        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List[Task]: List of task instances
        """
        result = await db.execute(select(Task).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, *, obj_in: Task) -> Task:
        """
        Create a new task.

        Args:
            db: Database session
            obj_in: Task instance to create

        Returns:
            Task: Created task instance
        """
        db.add(obj_in)
        await db.commit()
        await db.refresh(obj_in)
        return obj_in

    async def update(self, db: AsyncSession, *, db_obj: Task, obj_in: dict) -> Task:
        """
        Update an existing task.

        Args:
            db: Database session
            db_obj: Task instance to update
            obj_in: Update data dictionary

        Returns:
            Task: Updated task instance
        """
        for field, value in obj_in.items():
            setattr(db_obj, field, value)

        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, *, id: int) -> Optional[Task]:
        """
        Remove task by ID.

        Args:
            db: Database session
            id: Task ID

        Returns:
            Optional[Task]: Removed task instance if found
        """
        result = await db.execute(select(Task).where(Task.id == id))
        task = result.scalars().first()
        if task:
            await db.delete(task)
            await db.commit()
        return task


# Create repository instance
task_repo = TaskRepository()