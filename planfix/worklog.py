#!/usr/bin/env python
"""
Worklog API for Planfix REST API with caching.
"""

import logging
from typing import Any, TypedDict

from .base import BasePlanfixClient
from .cache import ReferenceCache
from .constants import DEFAULT_CACHE_TTL, MAX_PAGE_SIZE, FieldType
from .models import Comment

logger = logging.getLogger(__name__)


class FieldReference(TypedDict, total=False):
    """Field reference structure."""

    id: int
    type: int
    directoryId: int | None


class CustomFieldValue(TypedDict, total=False):
    """Custom field value structure."""

    id: int | str
    value: str
    date: str
    from_time: dict[str, str]  # "from" is reserved, using from_time
    to: dict[str, str]


class CustomFieldData(TypedDict, total=False):
    """Custom field data structure."""

    field: FieldReference | dict[str, Any]
    value: CustomFieldValue | dict[str, Any] | list[dict[str, str]]


class WorklogAPI:
    """API for working with worklog (time tracking) with caching."""

    def __init__(
        self,
        base_client: BasePlanfixClient,
        datatags_api: Any,  # DataTagsAPI
        directories_api: Any,  # DirectoriesAPI
        comments_api: Any,  # CommentsAPI
        cache: ReferenceCache | None = None,
    ):
        """
        Initialize Worklog API.

        Args:
            base_client: Base Planfix client instance.
            datatags_api: DataTagsAPI instance.
            directories_api: DirectoriesAPI instance.
            comments_api: CommentsAPI instance.
            cache: Optional cache instance for reference data.
                   If None, creates a new cache with default TTL (1 hour).
        """
        self._client = base_client
        self._datatags = datatags_api
        self._directories = directories_api
        self._comments = comments_api
        self._cache = cache or ReferenceCache(default_ttl=DEFAULT_CACHE_TTL)

    def find_worklog_datatag(self) -> int | None:
        """
        Find worklog data tag by searching for keywords in name.

        Worklog data tag ID is not fixed and may differ between Planfix accounts.
        This method searches for data tag with keywords like "фактическое", "actual",
        "worklog", "work time", etc. in its name.

        Priority: "фактическое"/"actual" keywords have higher priority than generic
        "время работы"/"work time" to avoid matching "Планируемое время работы".

        Returns:
            Data tag ID if found, None otherwise.

        Example:
            >>> worklog_id = client.worklog.find_worklog_datatag()
            >>> if worklog_id:
            ...     print(f"Found worklog data tag: {worklog_id}")
        """
        cache_key = "worklog_datatag_id"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        datatags = self._datatags.get_datatags(
            page_size=MAX_PAGE_SIZE, fields="id,name"
        )

        # Priority keywords (exact match preferred)
        priority_keywords = [
            "фактическое",
            "actual",
            "worklog",
            "work log",
        ]

        # Secondary keywords (fallback)
        secondary_keywords = [
            "время работы",
            "work time",
            "time tracking",
        ]

        # First pass: look for priority keywords
        for dt in datatags:
            if dt.name:
                name_lower = dt.name.lower()
                # Skip "планируемое" (planned) - it's not worklog
                if "планируемое" in name_lower or "planned" in name_lower:
                    continue
                if any(keyword in name_lower for keyword in priority_keywords):
                    self._cache.set(cache_key, dt.id)
                    return dt.id

        # Second pass: look for secondary keywords
        for dt in datatags:
            if dt.name:
                name_lower = dt.name.lower()
                # Skip "планируемое" (planned) - it's not worklog
                if "планируемое" in name_lower or "planned" in name_lower:
                    continue
                if any(keyword in name_lower for keyword in secondary_keywords):
                    self._cache.set(cache_key, dt.id)
                    return dt.id

        return None

    def get_work_types_from_worklog(
        self,
        datatag_id: int | None = None,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        use_cache: bool = True,
    ) -> dict[int, str]:
        """
        Get work types from existing worklog entries (with caching).

        This method extracts unique work types from worklog entries by analyzing
        existing entries. This is useful when directory entries don't have names
        in the directory list, but worklog entries contain the names.

        Args:
            datatag_id: Worklog data tag ID. If None, will be found automatically.
            offset: Offset for pagination.
            page_size: Page size, maximum 100.
            use_cache: If True, use cache for work types (default: True).
                      Cache is only used when offset=0.

        Returns:
            Dictionary mapping work type keys to names: {key: name}

        Example:
            >>> work_types = client.worklog.get_work_types_from_worklog()
            >>> print(f"Found {len(work_types)} work types")
            >>> for key, name in work_types.items():
            ...     print(f"  {key}: {name}")
        """
        if datatag_id is None:
            datatag_id = self.find_worklog_datatag()
            if not datatag_id:
                raise ValueError("Worklog data tag not found")

        # Only cache full work types list (offset=0)
        cache_key = None
        if use_cache and offset == 0:
            cache_key = f"worklog_{datatag_id}_work_types"

            cached = self._cache.get(cache_key)
            if cached is not None:
                return cached

        # Get field IDs to find work type field
        field_ids = self.get_worklog_field_ids(datatag_id)
        work_type_field_id = field_ids.get("work_type")

        if not work_type_field_id:
            return {}

        # Get worklog entries with work type field
        entries = self._datatags.get_datatag_entries(
            datatag_id=datatag_id,
            offset=offset,
            page_size=page_size,
            fields=f"dataTag,key,customFieldData,{work_type_field_id}",
        )

        # Extract unique work types
        work_types: dict[int, str] = {}
        for entry in entries:
            # custom_field_data comes from API as list[dict[str, Any]] - Any is expected
            for field_data_raw in entry.custom_field_data or []:  # type: ignore[assignment]
                # Type-safe access to field data
                # field_data_raw is dict[str, Any] from API - Any is expected
                field_obj = field_data_raw.get("field")  # type: ignore[assignment]
                if not isinstance(field_obj, dict):
                    continue

                # field_obj is dict[str, Any] from API - Any is expected
                field_id_raw = field_obj.get("id")  # type: ignore[assignment]
                field_id: int | None = (
                    field_id_raw if isinstance(field_id_raw, int) else None
                )
                field_type_raw = field_obj.get("type")  # type: ignore[assignment]
                field_type: int | None = (
                    field_type_raw if isinstance(field_type_raw, int) else None
                )

                if (
                    field_id == work_type_field_id
                    and field_type == FieldType.DIRECTORY_ENTRY
                ):  # Directory entry
                    # value_obj is dict[str, Any] from API - Any is expected
                    value_obj = field_data_raw.get("value")  # type: ignore[assignment]
                    if not isinstance(value_obj, dict):
                        continue

                    # value_obj is dict[str, Any] from API - Any is expected
                    work_type_key_raw = value_obj.get("id")  # type: ignore[assignment]
                    work_type_key: int | None = (
                        work_type_key_raw
                        if isinstance(work_type_key_raw, int)
                        else None
                    )
                    work_type_name_raw = value_obj.get("value", "")  # type: ignore[assignment]
                    work_type_name: str = (
                        work_type_name_raw
                        if isinstance(work_type_name_raw, str)
                        else ""
                    )

                    if work_type_key and work_type_key not in work_types:
                        if work_type_name:
                            # Name already in worklog entry - use it
                            work_types[work_type_key] = work_type_name
                        else:
                            # Name not in worklog entry - try to get from directory
                            # Note: Some entries may not exist in directory
                            # (archived/deleted)
                            # field_obj is dict[str, Any] from API - Any is expected
                            directory_id_raw = field_obj.get("directoryId")  # type: ignore[assignment]
                            directory_id: int | None = (
                                directory_id_raw
                                if isinstance(directory_id_raw, int)
                                else None
                            )
                            if directory_id:
                                try:
                                    dir_entry = self._directories.get_directory_entry(
                                        directory_id,
                                        work_type_key,
                                        fields="id,name,key",
                                    )
                                    if dir_entry.name:
                                        work_types[work_type_key] = dir_entry.name
                                except (ValueError, KeyError, AttributeError) as e:
                                    # Entry doesn't exist in directory
                                    # (archived/deleted) - skip it
                                    logger.debug(
                                        f"Skipping directory entry {work_type_key}: {e}"
                                    )
                                except Exception as e:
                                    # Unexpected error - log but continue
                                    logger.warning(
                                        f"Unexpected error getting directory entry "
                                        f"{work_type_key}: {e}"
                                    )
                    break

        # Cache work types
        if cache_key:
            self._cache.set(cache_key, work_types)

        return work_types

    def get_worklog_field_ids(
        self, datatag_id: int | None = None
    ) -> dict[str, int | None]:
        """
        Get field IDs for worklog data tag (with caching).

        Returns a dictionary with field IDs mapped to field names:
        - 'date': Date field ID
        - 'time': Time period field ID
        - 'work_type': Work type (directory entry) field ID (if exists)
        - 'work_type_directory_id': Directory ID for work type field (if exists)
        - 'employee': Employee (users array) field ID (if exists)

        Args:
            datatag_id: Worklog data tag ID. If None, will be found automatically.

        Returns:
            Dictionary with field IDs.

        Example:
            >>> field_ids = client.worklog.get_worklog_field_ids()
            >>> print(f"Date field ID: {field_ids['date']}")
            >>> print(f"Time field ID: {field_ids['time']}")
        """
        if datatag_id is None:
            datatag_id = self.find_worklog_datatag()
            if not datatag_id:
                raise ValueError("Worklog data tag not found")

        cache_key = f"worklog_{datatag_id}_field_ids"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        datatag = self._datatags.get_datatag(datatag_id, fields="id,name,fields")

        field_ids: dict[str, int | None] = {}
        # datatag.fields is list[dict[str, Any]] from API - Any is expected
        for field_raw in datatag.fields or []:  # type: ignore[assignment]
            if not isinstance(field_raw, dict):
                continue

            # field_raw is dict[str, Any] from API - Any is expected
            field_name_raw = field_raw.get("name")  # type: ignore[assignment]
            field_name = (
                field_name_raw.lower() if isinstance(field_name_raw, str) else ""
            )
            field_id_raw = field_raw.get("id")  # type: ignore[assignment]
            field_id: int | None = (
                field_id_raw if isinstance(field_id_raw, int) else None
            )
            field_type_raw = field_raw.get("type")  # type: ignore[assignment]
            field_type: int | None = (
                field_type_raw if isinstance(field_type_raw, int) else None
            )

            if "дата" in field_name or "date" in field_name:
                field_ids["date"] = field_id
            elif (
                "время" in field_name
                or "период" in field_name
                or "time" in field_name
                or "period" in field_name
            ):
                if field_type == FieldType.PERIOD_OF_TIME:
                    field_ids["time"] = field_id
            elif "вид" in field_name or "work" in field_name:
                if field_type == FieldType.DIRECTORY_ENTRY:
                    field_ids["work_type"] = field_id
                    # field_raw is dict[str, Any] from API - Any is expected
                    directory_id_raw = field_raw.get("directoryId")  # type: ignore[assignment]
                    field_ids["work_type_directory_id"] = (
                        directory_id_raw if isinstance(directory_id_raw, int) else None
                    )
            elif (
                "сотрудник" in field_name or "employee" in field_name
            ) and field_type == FieldType.USERS_ARRAY:
                field_ids["employee"] = field_id

        self._cache.set(cache_key, field_ids)
        return field_ids

    def create_worklog_entry(
        self,
        task_id: int,
        date: str,  # "DD-MM-YYYY"
        start_time: str,  # "HH:MM"
        end_time: str,  # "HH:MM"
        work_type_key: int | None = None,  # Directory entry key
        employee_id: str | None = None,  # "user:123"
        comment_text: str | None = None,
        silent: bool = True,
        datatag_id: int | None = None,  # If None, will be found automatically
    ) -> Comment:
        """
        Create worklog entry with simplified interface.

        This is a convenience method that simplifies creating worklog entries
        by automatically finding worklog data tag and field IDs.

        Args:
            task_id: Task ID.
            date: Date in format "DD-MM-YYYY".
            start_time: Start time in format "HH:MM".
            end_time: End time in format "HH:MM".
            work_type_key: Optional directory entry key for work type.
            employee_id: Optional employee ID in format "user:123".
                   **Note:** Employee is determined automatically from logged-in user,
                   so this parameter is usually not needed.
            comment_text: Optional comment text. Will be added after worklog entry
                   creation using `update_task_comment()` (API doesn't support
                   description in data tag entry request).
            silent: If True, add without notifications.
            datatag_id: Worklog data tag ID. If None, will be found automatically.

        Returns:
            Created Comment object.

        Example:
            >>> comment = client.worklog.create_worklog_entry(
            ...     task_id=1470,
            ...     date="27-01-2025",
            ...     start_time="10:00",
            ...     end_time="12:00",
            ...     comment_text="Работа выполнена: 2ч 0м"
            ... )
            >>> # Comment text is added automatically after worklog entry creation
        """
        # Find worklog data tag if not specified
        if datatag_id is None:
            datatag_id = self.find_worklog_datatag()
            if not datatag_id:
                raise ValueError("Worklog data tag not found")

        # Get field IDs
        field_ids = self.get_worklog_field_ids(datatag_id)

        # Create customFieldData
        custom_field_data = [
            {
                "field": {"id": field_ids["date"]},
                "value": {"date": date},
            },
            {
                "field": {"id": field_ids["time"]},
                "value": {
                    "from": {"time": start_time},
                    "to": {"time": end_time},
                },
            },
        ]

        # Add work type if specified
        # IMPORTANT: Use only {"id": <key>} format, without "value" field.
        # The API doesn't save "value" field, and web interface gets the name
        # from directory entry by key when displaying.
        if work_type_key and "work_type" in field_ids:
            custom_field_data.append(
                {
                    "field": {"id": field_ids["work_type"]},
                    "value": {"id": work_type_key},
                }
            )

        # Note: Employee is determined automatically from logged-in user.
        # Only add employee field if explicitly specified (rarely needed).
        if employee_id and "employee" in field_ids:
            employee_field_id = field_ids["employee"]
            if employee_field_id is not None:
                # Type: ignore needed because value can be list for users array
                # custom_field_data structure varies by field type - Any is expected
                # The value type differs for different field types (dict vs list)
                # This is a valid API structure, but type checker can't infer
                # union types for dynamic API data
                custom_field_data.append(
                    {  # pyright: ignore[reportArgumentType]
                        "field": {"id": employee_field_id},
                        "value": [{"id": employee_id}],
                    }
                )

        # Create items
        items = [{"customFieldData": custom_field_data}]

        # Add worklog entry (without description - API doesn't support it)
        comment = self._datatags.add_task_datatag_entry(
            task_id=task_id,
            datatag_id=datatag_id,
            items=items,
            silent=silent,
        )

        # Add comment text if specified (update comment after creation)
        if comment_text and comment.id:
            self._comments.update_task_comment(task_id, comment.id, comment_text)
            # Get updated comment with description
            comment = self._comments.get_comment(comment.id)

        return comment

    def clear_cache(self) -> None:
        """Clear worklog-related cache."""
        keys_to_remove = [
            key for key in self._cache.get_cache_keys() if key.startswith("worklog_")
        ]
        for key in keys_to_remove:
            self._cache.clear(key)
