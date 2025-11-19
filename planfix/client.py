#!/usr/bin/env python
"""
Main client for working with Planfix REST API.

This module provides the main PlanfixClient class that composes all API modules.
"""

from typing import Any

from .base import BasePlanfixClient
from .cache import ReferenceCache
from .comments import CommentsAPI
from .constants import DEFAULT_CACHE_TTL
from .contacts import ContactsAPI
from .datatags import DataTagsAPI
from .directories import DirectoriesAPI
from .projects import ProjectsAPI
from .tasks import TasksAPI
from .worklog import WorklogAPI


class PlanfixClient:
    """Main client for working with Planfix REST API."""

    def __init__(
        self,
        config: dict[str, Any],
        enable_logging: bool = True,
        console_logging: bool = True,
    ):
        """
        Initialize client.

        Args:
            config: Dictionary with configuration (api_url, api_token, account).
            enable_logging: Enable logging of requests and responses (default True).
            console_logging: Enable console logging (stderr). If False, logs
                           will be written only to file. Default True.
                           Useful for MCP servers to avoid false [error]
                           marks in Cursor.
        """
        # Initialize base client
        self._base = BasePlanfixClient(config, enable_logging, console_logging)

        # Initialize cache for reference data
        self._cache = ReferenceCache(default_ttl=DEFAULT_CACHE_TTL)

        # Initialize API modules
        self.tasks = TasksAPI(self._base)
        self.comments = CommentsAPI(self._base)
        self.contacts = ContactsAPI(self._base)
        self.projects = ProjectsAPI(self._base)
        self.datatags = DataTagsAPI(self._base)
        self.directories = DirectoriesAPI(self._base, cache=self._cache)
        self.worklog = WorklogAPI(
            self._base,
            datatags_api=self.datatags,
            directories_api=self.directories,
            comments_api=self.comments,
            cache=self._cache,
        )

    def ping(self) -> dict[str, str]:
        """
        Check the availability of the REST service.

        This method checks if the Planfix REST API is available and accessible.
        Useful for health checks and connection testing.

        Returns:
            Dictionary with result status: {"result": "success"}

        Raises:
            ValueError: If API returns an error response.
        """
        return self._base.ping()
