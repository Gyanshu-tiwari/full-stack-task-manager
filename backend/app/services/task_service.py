"""
Task service.

Handles task business logic operations.
"""

from sqlalchemy.ext.asyncio import AsyncSession

from app import schemas
from app.models.task_model import Task
from app.repositories.task_repo import task_repo
from app.utils.sanitizer import sanitize_text


class TaskService:
    """Service for task operations."""

    async def create_task(
        self, db: AsyncSession, *, task_in: schemas.TaskCreate, user_id: int
    ) -> Task:
        """
        Create a new task for a user.

        Args:
            db: Database session
            task_in: Task creation data
            user_id: User ID who owns the task

        Returns:
            Task: Created task instance
        """
        task_data = task_in.model_dump()

        # sanitize user input
        task_data["title"] = sanitize_text(task_data["title"])

        if task_data.get("description"):
            task_data["description"] = sanitize_text(task_data["description"])

        task_data["user_id"] = user_id

        task = Task(**task_data)
        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task

    async def update_task(
        self, db: AsyncSession, *, task: Task, task_in: schemas.TaskUpdate
    ) -> Task:
        """
        Update an existing task.

        Args:
            db: Database session
            task: Task instance to update
            task_in: Update data

        Returns:
            Task: Updated task instance
        """
        update_data = task_in.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            # Only sanitize text fields, not booleans
            if field in ("title", "description") and value:
                value = sanitize_text(value)
            setattr(task, field, value)

        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task


# Create service instance
task_service = TaskService()