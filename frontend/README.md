# Task Manager — React Frontend

A clean, production-structured React + Vite frontend that connects to a FastAPI backend.

---

## Getting Started

```bash
cd frontend
npm install
npm run dev
```

Then open **http://localhost:5173** in your browser.

---

## Requirements

- Node.js **v18+**
- FastAPI backend running at `http://127.0.0.1:8000`

---

## Folder Structure

```
src/
├── api/
│   └── axios.js          # Axios instance + JWT interceptor
├── components/
│   ├── Navbar.jsx         # Top navigation bar
│   └── TaskCard.jsx       # Reusable task display card
├── context/
│   └── AuthContext.jsx    # Global authentication state (React Context)
├── hooks/
│   └── useAuth.js         # Custom hook to consume AuthContext
├── pages/
│   ├── Login.jsx          # POST /auth/login
│   ├── Register.jsx       # POST /auth/register
│   └── Dashboard.jsx      # Full CRUD for /tasks
├── styles/
│   └── global.css         # All styles (no UI library)
├── utils/
│   └── token.js           # localStorage helpers for JWT
├── App.jsx                # Router + ProtectedRoute
└── main.jsx               # Entry point
```

---

## API Endpoints Used

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Create a new user account |
| POST | `/auth/login` | Authenticate and receive a JWT |
| GET | `/tasks` | List all tasks for the logged-in user |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update a task (title, description, completion) |
| DELETE | `/tasks/{id}` | Delete a task |

---

## Authentication Flow

1. User logs in via **Login page** → JWT stored in `localStorage`
2. Every API request automatically includes `Authorization: Bearer <token>` via the Axios interceptor
3. If a 401 is returned, the user is logged out and redirected to `/login`
4. Logout removes the token from `localStorage`

---

## Key Design Decisions

- **No UI library** — plain CSS for simplicity and portability
- **Axios interceptor** — single place to manage auth headers
- **React Context** — lightweight global state; no Redux needed
- **Protected routes** — unauthenticated users redirected to `/login`
- **Separation of concerns** — API logic, state, UI, and utilities in separate folders
