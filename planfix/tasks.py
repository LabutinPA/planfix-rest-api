#!/usr/bin/env python
"""
Tasks API for Planfix REST API.
"""

from typing import Any

from .base import BasePlanfixClient
from .constants import MAX_PAGE_SIZE
from .models import ChecklistItem, Task


class TasksAPI:
    """API for working with tasks."""

    def __init__(self, base_client: BasePlanfixClient):
        """
        Initialize Tasks API.

        Args:
            base_client: Base Planfix client instance.
        """
        self._client = base_client

    def get_task(self, task_id: int, fields: str | None = None) -> Task:
        """
        Get task by ID.

        Args:
            task_id: Task ID.
            fields: Fields to return (comma-separated).
                    Can contain system field names and/or custom field identifiers
                    (numeric IDs).
                    System fields: id, name, description, priority, status, processId,
                    resultChecking, type, assigner, parent, object, template, project,
                    counterparty, dateTime, startDateTime, endDateTime, hasStartDate,
                    hasEndDate, hasStartTime, hasEndTime, delayedTillDate,
                    actualCompletionDate, dateOfLastUpdate, duration, durationUnit,
                    durationType, overdue, closeToDeadLine, notAcceptedInTime,
                    inFavorites, isSummary, isSequential, assignees, participants,
                    auditors, recurrence, isDeleted, files, dataTags, sourceObjectId,
                    sourceDataVersion.
                    If not specified, returns common fields
                    (id, name, description, project, status, priority).

        Returns:
            Task object.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields
        else:
            # Default fields if not specified
            params["fields"] = "id,name,description,project,status,priority"
        response = self._client._request("GET", f"/task/{task_id}", params=params)
        return Task(**response.get("task", {}))

    def create_task(self, task_data: dict[str, Any]) -> Task:
        """
        Create a new task.

        Args:
            task_data: Task data (name, description, etc.).
                The 'description' field supports HTML markup. You can pass
                HTML directly. See HTML_FORMATTING_ANALYSIS.md for full list
                of supported elements.

        Returns:
            Task object.
        """
        response = self._client._request("POST", "/task/", data=task_data)

        # API may return {'task': {...}} or {'id': ...}
        task_id = response.get("task", {}).get("id") or response.get("id")

        # If API returned full task data, use it
        if (
            "task" in response
            and isinstance(response["task"], dict)
            and len(response["task"]) > 1
        ):
            return Task(**response["task"])

        # Otherwise, fetch full task data with all fields
        if task_id:
            return self.get_task(
                task_id, fields="id,name,description,project,status,priority"
            )

        return Task(**response.get("task", {}))

    def update_task(
        self,
        task_id: int,
        task_data: dict[str, Any],
        silent: bool = False,
        fields: str | None = None,
    ) -> Task:
        """
        Update task.

        Args:
            task_id: Task ID.
            task_data: Data to update.
                The 'description' field supports HTML markup. You can pass
                HTML directly. See HTML_FORMATTING_ANALYSIS.md for full list
                of supported elements.
            silent: If True, update without notifications.
            fields: Fields to return in response (comma-separated).
                   Can contain system field names and/or custom field identifiers
                   (numeric IDs).
                   System fields: id, name, description, priority, status, processId,
                   resultChecking, type, assigner, parent, object, template, project,
                   counterparty, dateTime, startDateTime, endDateTime, hasStartDate,
                   hasEndDate, hasStartTime, hasEndTime, delayedTillDate,
                   actualCompletionDate, dateOfLastUpdate, duration, durationUnit,
                   durationType, overdue, closeToDeadLine, notAcceptedInTime,
                   inFavorites, isSummary, isSequential, assignees, participants,
                   auditors, recurrence, isDeleted, files, dataTags, sourceObjectId,
                   sourceDataVersion.
                   If not specified, only task ID or empty Task object is returned.

        Returns:
            Task object.
        """
        # 'fields' must be a request parameter, not in body (API quirk)
        if "fields" in task_data:
            task_data = task_data.copy()
            fields_from_data = task_data.pop("fields")
            if fields is None:
                fields = fields_from_data

        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields

        response = self._client._request(
            "POST", f"/task/{task_id}", params=params, data=task_data, silent=silent
        )

        # API may return {'task': {...}} or just {'result': 'success'}
        if (
            "task" in response
            and isinstance(response["task"], dict)
            and len(response["task"]) > 1
        ):
            return Task(**response["task"])

        # If only result returned, fetch full task data
        return self.get_task(
            task_id, fields=fields or "id,name,description,project,status,priority"
        )

    def get_tasks(
        self,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        filters: list[dict[str, Any]] | None = None,
        fields: str | None = None,
    ) -> list[Task]:
        """
        Get list of tasks.

        Args:
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            filters: List of filter dictionaries. Each filter is a dict with keys:
                    - 'type' (int): Filter type (e.g., 1 for task name, 5 for project)
                    - 'operator' (str): Operator ('equal', 'like', 'greater',
                      'less', etc.)
                    - 'value': Filter value
                    Example: [{"type": 1, "operator": "like", "value": "разработка"}]
            fields: Fields to return (comma-separated).
                    Can contain system field names and/or custom field identifiers
                    (numeric IDs).
                    System fields: id, name, description, priority, status, processId,
                    resultChecking, type, assigner, parent, object, template, project,
                    counterparty, dateTime, startDateTime, endDateTime, hasStartDate,
                    hasEndDate, hasStartTime, hasEndTime, delayedTillDate,
                    actualCompletionDate, dateOfLastUpdate, duration, durationUnit,
                    durationType, overdue, closeToDeadLine, notAcceptedInTime,
                    inFavorites, isSummary, isSequential, assignees, participants,
                    auditors, recurrence, isDeleted, files, dataTags, sourceObjectId,
                    sourceDataVersion.
                    If not specified, only task ID is returned.

        Returns:
            List of Task objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if filters:
            data["filters"] = filters
        if fields:
            data["fields"] = fields

        response = self._client._request("POST", "/task/list", data=data)
        tasks_data = response.get("tasks", [])
        return [Task(**task) for task in tasks_data]

    def get_task_checklist(
        self,
        task_id: int,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        fields: str | None = None,
    ) -> list[ChecklistItem]:
        """
        Get task checklist items.

        Args:
            task_id: Task ID.
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, name, parent, isChecked, etc.
                   Can also include custom field identifiers (numeric IDs).
                   If not specified, only item ID is returned.
                   Recommended: "id,name,parent" for basic data.

        Returns:
            List of ChecklistItem objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if fields:
            data["fields"] = fields
        response = self._client._request(
            "POST", f"/task/{task_id}/checklist/list", data=data
        )
        # API quirk: returns 'items', not 'checklist'
        checklist_data = response.get("items", response.get("checklist", []))
        return [ChecklistItem(**item) for item in checklist_data]
