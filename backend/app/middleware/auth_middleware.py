"""
Authentication middleware.

Optional middleware for JWT token verification.
Note: Primary authentication is handled through FastAPI dependencies.
"""

from typing import Callable

from fastapi import Request, Response
from fastapi.responses import JSONResponse

from app.core.security import verify_token


class AuthMiddleware:
    """
    Middleware for JWT authentication.

    This is an optional middleware. Primary auth is handled via dependencies.
    """

    def __init__(self, app: Callable):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        # For HTTP requests, you could add token verification here
        # But dependencies are preferred for FastAPI
        await self.app(scope, receive, send)