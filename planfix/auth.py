#!/usr/bin/env python
"""
Module for working with Planfix API authorization.
"""


def get_auth_headers(token: str) -> dict[str, str]:
    """
    Get authorization headers for requests.

    Args:
        token: API token.

    Returns:
        Dictionary with authorization headers.
    """
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }


def get_auth_params(token: str) -> dict[str, str]:
    """
    Get authorization parameters for GET requests.

    Args:
        token: API token.

    Returns:
        Dictionary with authorization parameters.
    """
    return {
        "access_token": token,
    }
