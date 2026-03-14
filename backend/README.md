# 🚀 FastAPI Backend

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-Async-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A production-grade, asynchronous REST API built with **FastAPI**, featuring JWT authentication, role-based access control (RBAC), PostgreSQL integration, and a clean layered architecture.

[Features](#-features) • [Architecture](#-architecture) • [Getting Started](#-getting-started) • [API Reference](#-api-reference) • [Testing](#-testing) • [Deployment](#-deployment)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [API Reference](#-api-reference)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Contributing](#-contributing)

---

## 🌐 Overview

This project is a scalable, production-ready REST API built using **FastAPI** with full async support. It is designed with a clean separation of concerns across API, service, and data access layers — making it easy to maintain, test, and extend.

The API provides:
- Secure user authentication using **JWT tokens**
- Fine-grained authorization via **Role-Based Access Control (RBAC)**
- Full **CRUD task management**
- **External market data** integration (CoinGecko)
- Structured logging and strict Pydantic v2 validation

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 **JWT Authentication** | Stateless token-based auth with secure signing |
| 🛡️ **Role-Based Access Control** | Granular permission enforcement per endpoint |
| 🗄️ **Async PostgreSQL** | Non-blocking DB queries via SQLAlchemy + asyncpg |
| 🔄 **API Versioning** | Clean `/api/v1/` versioning strategy |
| ✅ **Pydantic v2 Validation** | Strict request/response schema validation |
| 📊 **Structured Logging** | JSON-formatted logs via structlog |
| 🌍 **External API Integration** | CoinGecko market data with retry logic (tenacity) |
| ⚡ **Async Endpoints** | Fully non-blocking I/O throughout |
| 🗃️ **Alembic Migrations** | Version-controlled database schema management |
| 🧪 **Pytest Test Suite** | Unit and integration tests with coverage reports |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Runtime** | Python 3.11+ |
| **Framework** | FastAPI |
| **Database** | PostgreSQL 15+ |
| **ORM** | SQLAlchemy (Async) |
| **Migrations** | Alembic |
| **Validation** | Pydantic v2 |
| **Auth** | python-jose, passlib |
| **HTTP Client** | httpx |
| **Retry Logic** | tenacity |
| **Logging** | structlog |
| **Testing** | Pytest, pytest-cov |
| **Config** | python-dotenv |

---

## 🏛️ Architecture

The system follows a **clean layered architecture** that decouples business logic, data access, and HTTP concerns:

```
Client
  │
  ▼
Router (API Layer)
  │  Route definitions, request parsing, response serialization
  ▼
Controller
  │  Input validation, orchestration, error mapping
  ▼
Service Layer
  │  Business logic, rules, external integrations
  ▼
Repository Layer
  │  Data access abstraction, query execution
  ▼
Database (PostgreSQL)
```

This pattern ensures:
- **Testability** — each layer can be independently mocked and tested
- **Maintainability** — changes in one layer don't cascade unpredictably
- **Scalability** — layers can be scaled or replaced independently

---

## 📁 Project Structure

```
app/
├── api/
│   └── v1/
│       ├── endpoints/          # Route handlers per resource
│       │   ├── auth.py
│       │   ├── tasks.py
│       │   └── market.py
│       └── router.py           # API v1 router aggregation
├── core/
│   ├── config.py               # App settings & env loading
│   ├── security.py             # JWT creation & verification
│   └── dependencies.py         # Shared FastAPI dependencies
├── db/
│   ├── base.py                 # SQLAlchemy base model
│   └── session.py              # Async session factory
├── models/                     # SQLAlchemy ORM models
├── schemas/                    # Pydantic v2 request/response schemas
├── services/                   # Business logic layer
├── repositories/               # Data access layer
├── middleware/                  # Custom request/response middleware
├── integrations/               # External API clients (e.g. CoinGecko)
├── utils/                      # Shared utilities & helpers
└── main.py                     # FastAPI app factory & startup
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- `pip` or a compatible package manager

### 1. Clone the Repository

```bash
git clone <repository-url>
cd python-api
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Then edit `.env` with your values (see [Configuration](#-configuration) below).

### 5. Run Database Migrations

```bash
alembic upgrade head
```

### 6. Start the Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API Base:** `http://localhost:8000/api/v1/`
- **Interactive Docs (Swagger):** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## ⚙️ Configuration

All configuration is managed via environment variables. Copy `.env.example` to `.env` and populate the following:

```env
# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/fastapi_db

# Security
SECRET_KEY=your-very-secret-key-here
JWT_SECRET=your-jwt-signing-secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# External Integrations
COINGECKO_API_URL=https://api.coingecko.com/api/v3

# App Settings
APP_ENV=development         # development | staging | production
DEBUG=true
LOG_LEVEL=info
```

> ⚠️ **Never commit your `.env` file.** It is already included in `.gitignore`.

---

## 📡 API Reference

### Authentication

#### Login

```http
POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=test@example.com&password=yourpassword
```

**Response:**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Using the Token

Include the token in all protected requests:

```http
Authorization: Bearer <access_token>
```

### Endpoints Overview

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/v1/auth/login` | ✅ | Obtain JWT token |
| `POST` | `/api/v1/auth/register` | ✅ | Register new user |
| `GET` | `/api/v1/users/me` | ✅ | Get current user profile |
| `GET` | `/api/v1/tasks/` | ✅ | List all tasks |
| `POST` | `/api/v1/tasks/` | ✅ | Create a task |
| `GET` | `/api/v1/tasks/{id}` | ✅ | Get task by ID |
| `PUT` | `/api/v1/tasks/{id}` | ✅ | Update a task |
| `DELETE` | `/api/v1/tasks/{id}` | ✅ Admin | Delete a task |
| `GET` | `/api/v1/market/prices` | ✅ | Fetch crypto market data |

> For full interactive documentation, visit `/docs` after starting the server.

---

## 🧪 Testing

### Run All Tests

```bash
pytest
```

### Run with Coverage Report

```bash
pytest --cov=app --cov-report=html
```

Coverage reports are generated in `htmlcov/index.html`.

### Test Structure

```
tests/
├── unit/
│   ├── test_services.py
│   └── test_repositories.py
├── integration/
│   ├── test_auth.py
│   └── test_tasks.py
└── conftest.py              # Fixtures, test DB setup
```

---

## 🐳 Deployment

### Docker

A `Dockerfile` and `docker-compose.yml` are provided for containerized deployment.

```bash
# Build and start all services
docker-compose up --build

# Run in detached mode
docker-compose up -d
```

### Production Checklist

- [ ] Set `APP_ENV=production` and `DEBUG=false`
- [ ] Use a strong, randomly generated `SECRET_KEY` and `JWT_SECRET`
- [ ] Deploy behind a reverse proxy (nginx, Traefik)
- [ ] Enable HTTPS / TLS termination
- [ ] Configure database connection pooling limits
- [ ] Set up centralized log aggregation (e.g. Datadog, CloudWatch)
- [ ] Add Redis for caching & rate limiting
- [ ] Configure health check endpoint monitoring

### Scalability Considerations

- **Async architecture** allows high concurrency with minimal threads
- **Connection pooling** via SQLAlchemy async engine prevents DB overload
- **Redis caching** can be plugged in at the service layer for hot data
- **Horizontal scaling** is supported — stateless JWT auth requires no sticky sessions
- **Docker + orchestration** (Kubernetes, ECS) ready for multi-replica deployments

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes with appropriate tests
4. Run the test suite: `pytest`
5. Commit your changes: `git commit -m 'feat: add your feature'`
6. Push to your branch: `git push origin feature/your-feature-name`
7. Open a Pull Request

Please follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages.

---

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

Made with ❤️ using [FastAPI](https://fastapi.tiangolo.com/)

</div>
