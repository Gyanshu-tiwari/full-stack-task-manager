"""
Input sanitization utilities.

Provides functions to clean user input and prevent XSS attacks.
"""

import bleach


def sanitize_text(value: str) -> str:
    """
    Remove HTML tags and unsafe content from user input.
    """
    if not value:
        return value

    return bleach.clean(value, strip=True)