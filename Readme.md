# Full Stack Task Manager

A minimal **full‑stack task management application** built with
**FastAPI (backend)** and **React + Vite (frontend)**.\
The project demonstrates a production‑style architecture including
authentication, REST APIs, PostgreSQL database integration, and a clean
frontend interface.

------------------------------------------------------------------------

# Project Overview

This project allows users to:

-   Register an account
-   Login using JWT authentication
-   Create tasks
-   View their tasks
-   Mark tasks as completed
-   Delete tasks

Each user can only see and manage their own tasks.

------------------------------------------------------------------------

# Tech Stack

## Backend

-   **FastAPI**
-   **SQLAlchemy (Async)**
-   **PostgreSQL**
-   **asyncpg**
-   **Alembic (Database migrations)**
-   **JWT Authentication**
-   **Repository Pattern Architecture**

## Frontend

-   **React**
-   **Vite**
-   **Axios**
-   **React Router**
-   **LocalStorage for token management**

------------------------------------------------------------------------

# Project Structure

    BasicAuthProject
    │
    ├── backend
    │   ├── app
    │   │   ├── api
    │   │   │   └── v1
    │   │   │       └── endpoints
    │   │   │           ├── auth.py
    │   │   │           └── tasks.py
    │   │   │
    │   │   ├── core
    │   │   │   ├── config.py
    │   │   │   └── security.py
    │   │   │
    │   │   ├── db
    │   │   │   ├── session.py
    │   │   │   └── base.py
    │   │   │
    │   │   ├── models
    │   │   │   ├── user.py
    │   │   │   └── task.py
    │   │   │
    │   │   ├── repositories
    │   │   │   ├── user_repo.py
    │   │   │   └── task_repo.py
    │   │   │
    │   │   ├── schemas
    │   │   │   ├── user.py
    │   │   │   └── task.py
    │   │   │
    │   │   ├── middleware
    │   │   │   └── logging_middleware.py
    │   │   │
    │   │   └── main.py
    │   │
    │   └── alembic
    │
    └── frontend
        ├── src
        │   ├── api
        │   │   └── axios.js
        │   │
        │   ├── components
        │   │   └── TaskCard.jsx
        │   │
        │   ├── hooks
        │   │   └── useAuth.js
        │   │
        │   ├── pages
        │   │   ├── Login.jsx
        │   │   ├── Register.jsx
        │   │   └── Dashboard.jsx
        │   │
        │   ├── utils
        │   │   └── token.js
        │   │
        │   └── App.jsx

------------------------------------------------------------------------

# Backend Setup

## 1 Install Dependencies

Create virtual environment:

    python -m venv .venv
    source .venv/bin/activate

Install requirements:

    pip install fastapi uvicorn sqlalchemy asyncpg alembic python-jose passlib

------------------------------------------------------------------------

## 2 Configure Environment

Create `.env`:

    DATABASE_URL=postgresql+asyncpg://fastapi_user:password@localhost/fastapi_db
    SECRET_KEY=your_secret_key
    ACCESS_TOKEN_EXPIRE_MINUTES=60

------------------------------------------------------------------------

## 3 Database Setup

Create database:

    createdb fastapi_db

Run migrations:

    alembic upgrade head

------------------------------------------------------------------------

## 4 Run Backend

    uvicorn app.main:app --reload

Backend will start at:

    http://localhost:8000

API docs:

    http://localhost:8000/docs

------------------------------------------------------------------------

# API Endpoints

## Auth

### Register

    POST /api/v1/auth/register

### Login

    POST /api/v1/auth/login

Returns a **JWT access token**.

------------------------------------------------------------------------

## Tasks

### Get tasks

    GET /api/v1/tasks/

### Create task

    POST /api/v1/tasks/

### Update task

    PUT /api/v1/tasks/{task_id}

### Delete task

    DELETE /api/v1/tasks/{task_id}

All task routes require **JWT authentication**.

------------------------------------------------------------------------

# Frontend Setup

Navigate to frontend:

    cd frontend

Install dependencies:

    npm install

Start development server:

    npm run dev

Frontend runs at:

    http://localhost:5173

------------------------------------------------------------------------

# Authentication Flow

1.  User logs in
2.  Backend returns JWT token
3.  Token is stored in **localStorage**
4.  Axios interceptor attaches token to every request

Example header:

    Authorization: Bearer <token>

------------------------------------------------------------------------

# Axios Configuration

Axios instance automatically attaches the JWT token.

    apiClient.interceptors.request.use((config) => {
      const token = getToken()

      if (token) {
        config.headers.Authorization = `Bearer ${token}`
      }

      return config
    })

------------------------------------------------------------------------

# Features

-   JWT authentication
-   Secure user‑specific tasks
-   REST API architecture
-   Repository pattern backend
-   React component architecture
-   Axios request interceptors
-   PostgreSQL database
-   Async database operations

------------------------------------------------------------------------

# Future Improvements

-   Refresh tokens
-   Pagination for tasks
-   Task categories
-   Task deadlines
-   Docker support
-   Deployment to cloud

------------------------------------------------------------------------

# Author

Developed as a **full‑stack practice project** using modern backend and
frontend technologies.

------------------------------------------------------------------------

# License

MIT License
