"""
Task management endpoints.

Handles CRUD operations for user tasks with proper authorization.
"""

from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import schemas
from app.db.session import get_db
from app.models.user_model import User
from app.repositories.task_repo import task_repo
from app.services.task_service import task_service
from app.api.v1.endpoints.users import get_current_user

router = APIRouter()


@router.get("/", response_model=List[schemas.Task])
async def read_tasks(
    *,
    db: AsyncSession = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Retrieve user's tasks.
    """
    tasks = await task_repo.get_user_tasks(db, user_id=current_user.id, skip=skip, limit=limit)
    return tasks


@router.post("/", response_model=schemas.Task)
async def create_task(
    *,
    db: AsyncSession = Depends(get_db),
    task_in: schemas.TaskCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Create new task for current user.
    """
    task = await task_service.create_task(db, task_in=task_in, user_id=current_user.id)
    return task


@router.get("/{task_id}", response_model=schemas.Task)
async def read_task(
    *,
    db: AsyncSession = Depends(get_db),
    task_id: int,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Get task by ID. User can only access their own tasks.
    """
    task = await task_repo.get(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    if task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    return task


@router.put("/{task_id}", response_model=schemas.Task)
async def update_task(
    *,
    db: AsyncSession = Depends(get_db),
    task_id: int,
    task_in: schemas.TaskUpdate,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Update task. User can only update their own tasks.
    """
    task = await task_repo.get(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    if task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    task = await task_service.update_task(db, task=task, task_in=task_in)
    return task


@router.delete("/{task_id}")
async def delete_task(
    *,
    db: AsyncSession = Depends(get_db),
    task_id: int,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Delete task. User can only delete their own tasks.
    """
    task = await task_repo.get(db, id=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    if task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    await task_repo.remove(db, id=task_id)
    return {"message": "Task deleted successfully"}