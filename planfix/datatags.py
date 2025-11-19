#!/usr/bin/env python
"""
Data Tags API for Planfix REST API.
"""

from typing import Any

from .base import BasePlanfixClient
from .constants import MAX_PAGE_SIZE
from .models import Comment, DataTag, DataTagEntry


class DataTagsAPI:
    """API for working with data tags."""

    def __init__(self, base_client: BasePlanfixClient):
        """
        Initialize Data Tags API.

        Args:
            base_client: Base Planfix client instance.
        """
        self._client = base_client

    def get_datatag(self, datatag_id: int, fields: str | None = None) -> DataTag:
        """
        Get data tag by ID.

        Args:
            datatag_id: Data tag ID.
            fields: Fields to return (comma-separated).
                   Can contain system field names (id, name, description)
                   and/or custom field identifiers (numeric IDs).
                   If not specified, only data tag ID is returned.

        Returns:
            DataTag object.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields
        response = self._client._request("GET", f"/datatag/{datatag_id}", params=params)
        return DataTag(**response.get("dataTag", {}))

    def get_datatags(
        self,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        filters: list[dict[str, Any]] | None = None,
        fields: str | None = None,
    ) -> list[DataTag]:
        """
        Get list of data tags.

        Args:
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            filters: List of filter dictionaries. Each filter is a dict with keys:
                    - 'type' (int): Filter type
                    - 'operator' (str): Operator ('equal', 'like', 'greater',
                      'less', etc.)
                    - 'value': Filter value
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, name, description, group, fields.
                   Can also include custom field identifiers (numeric IDs).
                   Common values:
                   - "id,name" - basic info
                   - "id,name,group" - with group info
                   - "id,name,group,fields" - full structure with field definitions
                   If not specified, only data tag ID is returned.

        Returns:
            List of DataTag objects. If fields parameter includes "fields",
            each DataTag will have fields attribute with field definitions.

        Example:
            >>> datatags = client.datatags.get_datatags(fields="id,name,group,fields")
            >>> for dt in datatags:
            ...     if dt.fields:
            ...         for field in dt.fields:
            ...             print(
            ...                 f"Field {field['id']}: {field['name']} "
            ...                 f"(type {field['type']})"
            ...             )
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if filters:
            data["filters"] = filters
        if fields:
            data["fields"] = fields

        response = self._client._request("POST", "/datatag/list", data=data)
        datatags_data = response.get("dataTags", [])
        return [DataTag(**datatag) for datatag in datatags_data]

    def get_datatag_entry(
        self, entry_key: int, fields: str | None = None
    ) -> DataTagEntry:
        """
        Get data tag entry by key.

        Args:
            entry_key: Data tag entry key.
            fields: Fields to return (comma-separated).
                   Can contain system field names (id, key, customFieldData)
                   and/or custom field identifiers (numeric IDs).
                   If not specified, only entry key is returned.

        Returns:
            DataTagEntry object.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields
        response = self._client._request(
            "GET", f"/datatag/entry/{entry_key}", params=params
        )
        return DataTagEntry(**response.get("entry", {}))

    def update_datatag_entry(
        self, entry_key: int, entry_data: dict[str, Any]
    ) -> DataTagEntry:
        """
        Update data tag entry.

        Args:
            entry_key: Data tag entry key.
            entry_data: Data tag entry data (customFieldData, etc.).

        Returns:
            Updated DataTagEntry object.
        """
        response = self._client._request(
            "POST", f"/datatag/entry/{entry_key}", data=entry_data
        )
        return DataTagEntry(**response.get("entry", {}))

    def delete_datatag_entry(self, entry_key: int) -> None:
        """
        Delete data tag entry.

        Args:
            entry_key: Data tag entry key.
        """
        self._client._request("DELETE", f"/datatag/entry/{entry_key}")

    def get_datatag_entries(
        self,
        datatag_id: int,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        filters: list[dict[str, Any]] | None = None,
        fields: str | None = None,
    ) -> list[DataTagEntry]:
        """
        Get list of data tag entries for a data tag.

        Args:
            datatag_id: Data tag ID.
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            filters: List of filter dictionaries. Each filter is a dict with keys:
                    - 'type' (int): Filter type (e.g., 2 for task)
                    - 'operator' (str): Operator ('equal', 'like', 'greater',
                      'less', etc.)
                    - 'value': Filter value
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, key, customFieldData.
                   Can also include custom field identifiers (numeric IDs).
                    IMPORTANT: To get customFieldData, you MUST specify field IDs
                    in fields parameter (e.g., "id,key,customFieldData,3,4,5,16").
                   If not specified, only entry key is returned.

        Returns:
            List of DataTagEntry objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if filters:
            data["filters"] = filters
        if fields:
            data["fields"] = fields

        response = self._client._request(
            "POST", f"/datatag/{datatag_id}/entry/list", data=data
        )
        entries_data = response.get("dataTagEntries", [])
        return [DataTagEntry(**entry) for entry in entries_data]

    def get_comment_datatag_entries(
        self,
        datatag_id: int,
        task_id: int,
        comment_id: int,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        fields: str | None = None,
    ) -> list[DataTagEntry]:
        """
        Get data tag entries for a task (comment_id parameter is ignored by API).

        ⚠️ **WARNING:** The `comment_id` parameter is ignored by the PlanFix API.
        This method returns ALL entries for the task, not filtered by comment.

        Args:
            datatag_id: Data tag ID.
            task_id: Task ID.
            comment_id: Comment ID (ignored by API, kept for API compatibility).
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            fields: Fields to return (comma-separated).
                    Can contain system field names (id, key, customFieldData,
                    dataTag, task, comment) and/or custom field identifiers
                    (numeric IDs).
                    If not specified, returns basic fields
                    (dataTag, key, customFieldData).

        Returns:
            List of DataTagEntry objects (all entries for the task).

        Note:
            Due to PlanFix API limitation, there is no way to get entries
            for a specific comment via REST API. This method returns all entries
            for the task, regardless of the comment_id value.
            Use `get_datatag_entries()` with task filter instead.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
            "taskId": task_id,
            "commentId": comment_id,
        }
        if fields:
            data["fields"] = fields
        else:
            # Default fields if not specified
            data["fields"] = "dataTag,key,customFieldData"

        response = self._client._request(
            "POST", f"/datatag/{datatag_id}/entry/list", data=data
        )
        entries_data = response.get("dataTagEntries", [])
        return [DataTagEntry(**entry) for entry in entries_data]

    def add_task_datatag_entry(
        self,
        task_id: int,
        datatag_id: int,
        items: list[dict[str, Any]],
        silent: bool = False,
    ) -> Comment:
        """
        Add data tag entry to task as new comment.

        **Important:** The `description` field cannot be passed in the request.
        To add text to the comment, either:
        1. Create a regular comment first, then add data tag entries to it using
           `add_task_datatag_entry_to_comment()`
        2. Create the data tag entry (this method), then update the comment text
           using `update_comment()` from CommentsAPI

        Args:
            task_id: Task ID.
            datatag_id: Data tag ID.
            items: List of items with customFieldData.
                   Each item should have structure:
                   [{"customFieldData": [{"field": {"id": field_id}, "value": value}]}]
            silent: If True, add without notifications.

        Returns:
            Created Comment object.

        Example:
            >>> comment = client.datatags.add_task_datatag_entry(
            ...     task_id=1470,
            ...     datatag_id=3,
            ...     items=[{"customFieldData": [...]}]
            ... )
            >>> # Add text to comment if needed
            >>> client.comments.update_task_comment(
            ...     1470, comment.id, "Работа выполнена"
            ... )
        """
        from .comments import CommentsAPI

        comments_api = CommentsAPI(self._client)

        data: dict[str, Any] = {
            "dataTag": {"id": datatag_id},
            "items": items,
        }

        params: dict[str, Any] = {}
        if silent:
            params["silent"] = "true"

        response = self._client._request(
            "POST", f"/task/{task_id}/datatags/", data=data, params=params
        )
        # API returns comment ID in 'id' or 'commentId' field
        comment_id = response.get("id") or response.get("commentId")
        if comment_id:
            return comments_api.get_comment(comment_id)
        # Fallback: return minimal comment object
        return Comment(**{"id": comment_id})

    def add_task_datatag_entry_to_comment(
        self,
        task_id: int,
        comment_id: int,
        datatag_id: int,
        items: list[dict[str, Any]],
        silent: bool = False,
    ) -> Comment:
        """
        Add data tag entry to existing task comment.

        Args:
            task_id: Task ID.
            comment_id: Comment ID.
            datatag_id: Data tag ID.
            items: List of items with customFieldData.
                   Each item should have structure:
                   [{"customFieldData": [{"field": {"id": field_id}, "value": value}]}]
            silent: If True, add without notifications.

        Returns:
            Updated Comment object.
        """
        from .comments import CommentsAPI

        comments_api = CommentsAPI(self._client)

        data: dict[str, Any] = {
            "dataTag": {"id": datatag_id},
            "items": items,
        }

        params: dict[str, Any] = {}
        if silent:
            params["silent"] = "true"

        response = self._client._request(
            "POST",
            f"/task/{task_id}/datatags/{comment_id}",
            data=data,
            params=params,
        )
        # API returns comment ID, fetch full comment
        comment_id_response = response.get("id")
        if comment_id_response:
            return comments_api.get_comment(comment_id_response)
        # Fallback: return minimal comment object
        return Comment({"id": comment_id_response})
