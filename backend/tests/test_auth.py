"""
Tests for authentication endpoints.

Tests user registration and login functionality.
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash
from app.models.user_model import User


@pytest.mark.asyncio
async def test_register_user(client: AsyncClient, test_db: AsyncSession):
    """Test user registration."""
    user_data = {
        "email": "test@example.com",
        "password": "testpassword",
        "role": "user"
    }

    response = await client.post("/api/v1/auth/register", json=user_data)

    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["role"] == user_data["role"]
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_register_duplicate_user(client: AsyncClient, test_db: AsyncSession):
    """Test registering a user with existing email."""
    user_data = {
        "email": "duplicate@example.com",
        "password": "testpassword",
        "role": "user"
    }

    # First registration
    response1 = await client.post("/api/v1/auth/register", json=user_data)
    assert response1.status_code == 200

    # Second registration with same email
    response2 = await client.post("/api/v1/auth/register", json=user_data)
    assert response2.status_code == 400
    assert "already exists" in response2.json()["detail"]


@pytest.mark.asyncio
async def test_login_success(client: AsyncClient, test_db: AsyncSession):
    """Test successful user login."""
    # Create test user
    user = User(
        email="login@example.com",
        hashed_password=get_password_hash("testpassword"),
        role="user"
    )
    test_db.add(user)
    await test_db.commit()

    login_data = {
        "username": "login@example.com",
        "password": "testpassword"
    }

    response = await client.post("/api/v1/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert "user" in data


@pytest.mark.asyncio
async def test_login_invalid_credentials(client: AsyncClient):
    """Test login with invalid credentials."""
    login_data = {
        "username": "invalid@example.com",
        "password": "wrongpassword"
    }

    response = await client.post("/api/v1/auth/login", data=login_data)

    assert response.status_code == 401
    assert "Incorrect email or password" in response.json()["detail"]