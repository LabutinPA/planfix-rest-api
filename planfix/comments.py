#!/usr/bin/env python
"""
Comments API for Planfix REST API.
"""

from typing import Any

from .base import BasePlanfixClient
from .constants import MAX_PAGE_SIZE
from .models import Comment


class CommentsAPI:
    """API for working with comments."""

    def __init__(self, base_client: BasePlanfixClient):
        """
        Initialize Comments API.

        Args:
            base_client: Base Planfix client instance.
        """
        self._client = base_client

    def get_task_comments(
        self,
        task_id: int,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        fields: str | None = None,
        include_data_tags: bool = False,
    ) -> list[Comment]:
        """
        Get list of task comments.

        Args:
            task_id: Task ID.
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            fields: Fields to return (comma-separated).
                    Can contain system field names and/or custom field identifiers
                    (numeric IDs).
                    System fields: id, dateTime, type, fromType, description, task,
                    project, contact, owner, isDeleted, isPinned, isHidden,
                    isNotRead, recipients, reminders, dataTags, files,
                    changeTaskStartDate, changeTaskExpectDate, changeStatus,
                    sourceObjectId, sourceDataVersion.
                    If not specified, returns default fields
                    (id, description, owner, dateTime).
            include_data_tags: If True, adds 'dataTags' to fields parameter.
                              This returns analytics entries (data tag entries)
                              attached to each comment.

        Returns:
            List of Comment objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if fields:
            field_list = fields.split(",")
            if include_data_tags and "dataTags" not in field_list:
                field_list.append("dataTags")
            data["fields"] = ",".join(field_list)
        else:
            # Default fields if not specified
            default_fields = "id,description,owner,dateTime"
            if include_data_tags:
                default_fields += ",dataTags"
            data["fields"] = default_fields
        response = self._client._request(
            "POST", f"/task/{task_id}/comments/list", data=data
        )
        comments_data = response.get("comments", [])
        return [Comment(**comment) for comment in comments_data]

    def add_task_comment(self, task_id: int, text: str, **kwargs: Any) -> Comment:
        """
        Add comment to task.

        Args:
            task_id: Task ID.
            text: Comment text. Can contain HTML markup for formatting.
                  Supported HTML elements: <p>, <br>, <strong>, <em>, <h1>-<h3>,
                  <ul>, <ol>, <li>, <table>, <pre>, <code>, <a>, <img>, etc.
                  See HTML_FORMATTING_ANALYSIS.md for full list of supported elements.
            **kwargs: Additional optional parameters:
                - owner: dict - Comment owner (e.g., {'id': 'contact:10'})
                - is_pinned: bool - Whether comment is pinned
                - is_hidden: bool - Whether comment is hidden
                - recipients: dict - Notification recipients
                - date_time: dict - Comment date and time
                - source_id: str - External application UUID
                - source_object_id: str - External system object UUID
                - source_data_version: str - Data version for synchronization

        Returns:
            Comment object.

        Example:
            >>> comment = client.comments.add_task_comment(12345, "Comment text")
            >>> comment = client.comments.add_task_comment(
            ...     12345,
            ...     "<p><strong>HTML comment</strong></p>",
            ...     owner={'id': 'contact:10'},
            ...     is_pinned=True
            ... )
        """
        # Planfix REST API expects 'description', not 'text'
        data = {"description": text}

        if "owner" in kwargs:
            data["owner"] = kwargs["owner"]
        if "is_pinned" in kwargs:
            data["isPinned"] = kwargs["is_pinned"]
        if "is_hidden" in kwargs:
            data["isHidden"] = kwargs["is_hidden"]
        if "recipients" in kwargs:
            data["recipients"] = kwargs["recipients"]
        if "date_time" in kwargs:
            data["dateTime"] = kwargs["date_time"]
        if "source_id" in kwargs:
            data["sourceId"] = kwargs["source_id"]
        if "source_object_id" in kwargs:
            data["sourceObjectId"] = kwargs["source_object_id"]
        if "source_data_version" in kwargs:
            data["sourceDataVersion"] = kwargs["source_data_version"]

        response = self._client._request(
            "POST", f"/task/{task_id}/comments/", data=data
        )
        # API may return {'comment': {...}} or {'id': ...}
        comment_id = response.get("comment", {}).get("id") or response.get("id")

        # If API returned full comment data, use it
        if (
            "comment" in response
            and isinstance(response["comment"], dict)
            and len(response["comment"]) > 1
        ):
            return Comment(**response["comment"])

        # Otherwise, fetch full comment data
        if comment_id:
            comments = self.get_task_comments(task_id)
            for comment in comments:
                if comment.id == comment_id:
                    return comment

        return Comment(**response.get("comment", {}))

    def update_task_comment(
        self, task_id: int, comment_id: int, text: str, **kwargs: Any
    ) -> Comment:
        """
        Update task comment.

        Args:
            task_id: Task ID.
            comment_id: Comment ID.
            text: New comment text.
            **kwargs: Additional optional parameters:
                - is_pinned: bool - Whether comment is pinned
                - is_hidden: bool - Whether comment is hidden
                - recipients: dict - Notification recipients
                - files: list - List of files (e.g., [{'id': 115234}])

        Returns:
            Comment object.
        """
        # Planfix REST API expects 'description', not 'text'
        data = {"description": text}

        if "is_pinned" in kwargs:
            data["isPinned"] = kwargs["is_pinned"]
        if "is_hidden" in kwargs:
            data["isHidden"] = kwargs["is_hidden"]
        if "recipients" in kwargs:
            data["recipients"] = kwargs["recipients"]
        if "files" in kwargs:
            data["files"] = kwargs["files"]

        response = self._client._request(
            "POST", f"/task/{task_id}/comments/{comment_id}", data=data
        )

        # API may return {'comment': {...}} or just {'result': 'success'}
        if (
            "comment" in response
            and isinstance(response["comment"], dict)
            and len(response["comment"]) > 1
        ):
            return Comment(**response["comment"])

        # If only result returned, fetch full comment data
        return self.get_comment(comment_id)

    def get_comment(
        self,
        comment_id: int,
        fields: str | None = None,
        include_data_tags: bool = False,
    ) -> Comment:
        """
        Get comment by ID.

        Args:
            comment_id: Comment ID.
            fields: Fields to return (comma-separated).
                   Can contain system field names and/or custom field identifiers
                   (numeric IDs).
                   System fields: id, dateTime, type, fromType, description, task,
                   project, contact, owner, isDeleted, isPinned, isHidden,
                   isNotRead, recipients, reminders, dataTags, files,
                   changeTaskStartDate, changeTaskExpectDate, changeStatus,
                   sourceObjectId, sourceDataVersion.
                   If not specified, returns default fields
                   (id, description, owner, dateTime).
            include_data_tags: If True, adds 'dataTags' to fields parameter.
                              This returns analytics entries (data tag entries)
                              attached to the comment.

        Returns:
            Comment object.
        """
        params: dict[str, Any] = {}
        if fields:
            field_list = fields.split(",")
            if include_data_tags and "dataTags" not in field_list:
                field_list.append("dataTags")
            params["fields"] = ",".join(field_list)
        else:
            # Default fields if not specified
            default_fields = "id,description,owner,dateTime"
            if include_data_tags:
                default_fields += ",dataTags"
            params["fields"] = default_fields
        response = self._client._request("GET", f"/comment/{comment_id}", params=params)
        return Comment(**response.get("comment", {}))

    def delete_comment(self, comment_id: int) -> None:
        """
        Delete comment.

        Args:
            comment_id: Comment ID.
        """
        self._client._request("DELETE", f"/comment/{comment_id}")
