"""
Tests for task endpoints.

Tests task CRUD operations with authentication.
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash
from app.models.user_model import User
from app.models.task_model import Task


@pytest.fixture
async def test_user(test_db: AsyncSession):
    """Create a test user."""
    user = User(
        email="taskuser@example.com",
        hashed_password=get_password_hash("testpassword"),
        role="user"
    )
    test_db.add(user)
    await test_db.commit()
    await test_db.refresh(user)
    return user


@pytest.fixture
async def auth_token(client: AsyncClient, test_user):
    """Get authentication token for test user."""
    login_data = {
        "username": test_user.email,
        "password": "testpassword"
    }
    response = await client.post("/api/v1/auth/login", data=login_data)
    return response.json()["access_token"]


@pytest.mark.asyncio
async def test_create_task(client: AsyncClient, auth_token: str):
    """Test creating a new task."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    task_data = {
        "title": "Test Task",
        "description": "This is a test task"
    }

    response = await client.post("/api/v1/tasks/", json=task_data, headers=headers)

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert "id" in data
    assert "user_id" in data


@pytest.mark.asyncio
async def test_get_user_tasks(client: AsyncClient, test_db: AsyncSession, auth_token: str, test_user: User):
    """Test retrieving user's tasks."""
    # Create test tasks
    task1 = Task(title="Task 1", description="Description 1", user_id=test_user.id)
    task2 = Task(title="Task 2", description="Description 2", user_id=test_user.id)
    test_db.add(task1)
    test_db.add(task2)
    await test_db.commit()

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = await client.get("/api/v1/tasks/", headers=headers)

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"


@pytest.mark.asyncio
async def test_get_task_by_id(client: AsyncClient, test_db: AsyncSession, auth_token: str, test_user: User):
    """Test retrieving a specific task."""
    # Create test task
    task = Task(title="Specific Task", description="Specific description", user_id=test_user.id)
    test_db.add(task)
    await test_db.commit()
    await test_db.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = await client.get(f"/api/v1/tasks/{task.id}", headers=headers)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task.id
    assert data["title"] == "Specific Task"


@pytest.mark.asyncio
async def test_update_task(client: AsyncClient, test_db: AsyncSession, auth_token: str, test_user: User):
    """Test updating a task."""
    # Create test task
    task = Task(title="Original Task", description="Original description", user_id=test_user.id)
    test_db.add(task)
    await test_db.commit()
    await test_db.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    update_data = {
        "title": "Updated Task",
        "description": "Updated description"
    }

    response = await client.put(f"/api/v1/tasks/{task.id}", json=update_data, headers=headers)

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["description"] == "Updated description"


@pytest.mark.asyncio
async def test_delete_task(client: AsyncClient, test_db: AsyncSession, auth_token: str, test_user: User):
    """Test deleting a task."""
    # Create test task
    task = Task(title="Task to Delete", description="Will be deleted", user_id=test_user.id)
    test_db.add(task)
    await test_db.commit()
    await test_db.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = await client.delete(f"/api/v1/tasks/{task.id}", headers=headers)

    assert response.status_code == 200
    assert "deleted successfully" in response.json()["message"]


@pytest.mark.asyncio
async def test_access_other_user_task(client: AsyncClient, test_db: AsyncSession, auth_token: str):
    """Test that user cannot access another user's task."""
    # Create another user and their task
    other_user = User(
        email="other@example.com",
        hashed_password=get_password_hash("password"),
        role="user"
    )
    test_db.add(other_user)
    await test_db.commit()

    other_task = Task(title="Other User's Task", user_id=other_user.id)
    test_db.add(other_task)
    await test_db.commit()
    await test_db.refresh(other_task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = await client.get(f"/api/v1/tasks/{other_task.id}", headers=headers)

    assert response.status_code == 403
    assert "Not enough permissions" in response.json()["detail"]