"""
Utility helper functions.

Common utility functions used across the application.
"""

from typing import Any, Dict


def create_response(
    success: bool,
    data: Any = None,
    message: str = "",
    status_code: int = 200
) -> Dict[str, Any]:
    """
    Create a standardized API response.

    Args:
        success: Whether the operation was successful
        data: Response data
        message: Response message
        status_code: HTTP status code

    Returns:
        Dict containing standardized response
    """
    response = {
        "success": success,
        "message": message,
    }

    if data is not None:
        response["data"] = data

    return response


def paginate_response(
    items: list,
    total: int,
    page: int,
    per_page: int,
    success: bool = True,
    message: str = ""
) -> Dict[str, Any]:
    """
    Create a paginated response.

    Args:
        items: List of items for current page
        total: Total number of items
        page: Current page number
        per_page: Items per page
        success: Whether the operation was successful
        message: Response message

    Returns:
        Dict containing paginated response
    """
    return {
        "success": success,
        "data": items,
        "message": message,
        "pagination": {
            "total": total,
            "page": page,
            "per_page": per_page,
            "pages": (total + per_page - 1) // per_page,  # Ceiling division
        },
    }