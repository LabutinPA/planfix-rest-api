#!/usr/bin/env python
"""
Projects API for Planfix REST API.
"""

from typing import Any

from .base import BasePlanfixClient
from .constants import MAX_PAGE_SIZE
from .models import Project


class ProjectsAPI:
    """API for working with projects."""

    def __init__(self, base_client: BasePlanfixClient):
        """
        Initialize Projects API.

        Args:
            base_client: Base Planfix client instance.
        """
        self._client = base_client

    def get_project(self, project_id: int, fields: str | None = None) -> Project:
        """
        Get project by ID.

        Args:
            project_id: Project ID.
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, name, description, status, owner,
                   parent, template, group, counterparty, startDate, endDate,
                   hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline,
                   hasEndDate, assignees, participants, auditors, clientManagers,
                   isDeleted, sourceObjectId, sourceDataVersion.
                   Can also include custom field identifiers (numeric IDs).
                   If not specified, only project ID is returned.

        Returns:
            Project object.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields
        response = self._client._request("GET", f"/project/{project_id}", params=params)
        return Project(**response.get("project", {}))

    def get_projects(
        self,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        filters: list[dict[str, Any]] | None = None,
        fields: str | None = None,
    ) -> list[Project]:
        """
        Get list of projects.

        Args:
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            filters: List of filter dictionaries. Each filter is a dict with keys:
                    - 'type' (int): Filter type
                    - 'operator' (str): Operator ('equal', 'like', 'greater',
                      'less', etc.)
                    - 'value': Filter value
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, name, description, status, owner,
                   parent, template, group, counterparty, startDate, endDate,
                   hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline,
                   hasEndDate, assignees, participants, auditors, clientManagers,
                   isDeleted, sourceObjectId, sourceDataVersion.
                   Can also include custom field identifiers (numeric IDs).
                   If not specified, only project ID is returned.

        Returns:
            List of Project objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if filters:
            data["filters"] = filters
        if fields:
            data["fields"] = fields

        response = self._client._request("POST", "/project/list", data=data)
        projects_data = response.get("projects", [])
        return [Project(**project) for project in projects_data]
