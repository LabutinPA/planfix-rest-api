#!/usr/bin/env python
"""
Directories API for Planfix REST API with caching.
"""

import json
from typing import Any

from .base import BasePlanfixClient
from .cache import ReferenceCache
from .constants import DEFAULT_CACHE_TTL, MAX_PAGE_SIZE
from .models import DirectoryEntry


class DirectoriesAPI:
    """API for working with directories (with caching)."""

    def __init__(
        self, base_client: BasePlanfixClient, cache: ReferenceCache | None = None
    ):
        """
        Initialize Directories API.

        Args:
            base_client: Base Planfix client instance.
            cache: Optional cache instance for reference data.
                   If None, creates a new cache with default TTL (1 hour).
        """
        self._client = base_client
        self._cache = cache or ReferenceCache(default_ttl=DEFAULT_CACHE_TTL)

    def get_directory_entries(
        self,
        directory_id: int,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        fields: str | None = None,
        filters: str | None = None,
        use_cache: bool = True,
    ) -> list[DirectoryEntry]:
        """
        Get list of directory entries (with caching).

        Args:
            directory_id: Directory ID.
            offset: Offset for pagination.
            page_size: Page size, maximum 100.
            fields: Fields to return (comma-separated).
            filters: Filters for entries (JSON string).
            use_cache: If True, use cache for reference data (default: True).
                      Cache is only used when offset=0 and no filters.

        Returns:
            List of DirectoryEntry objects.
        """
        # Only cache full directory lists (offset=0, no filters)
        cache_key = None
        if use_cache and offset == 0 and filters is None:
            cache_key = f"directory_{directory_id}_entries_{fields or 'default'}"

            cached = self._cache.get(cache_key)
            if cached is not None:
                return cached

        data: dict[str, Any] = {"offset": offset, "pageSize": page_size}
        if fields:
            data["fields"] = fields
        if filters:
            data["filters"] = json.loads(filters)

        response = self._client._request(
            "POST", f"/directory/{directory_id}/entry/list", data=data
        )
        entries = [
            DirectoryEntry(**entry) for entry in response.get("directoryEntries", [])
        ]

        # Cache full directory lists
        if cache_key:
            self._cache.set(cache_key, entries)

        return entries

    def get_directory_entry(
        self,
        directory_id: int,
        entry_key: int,
        fields: str | None = None,
        use_cache: bool = True,
    ) -> DirectoryEntry:
        """
        Get directory entry by key (with caching).

        Args:
            directory_id: Directory ID.
            entry_key: Directory entry key (not ID!).
            fields: Fields to return (comma-separated).
            use_cache: If True, use cache for reference data (default: True).

        Returns:
            DirectoryEntry object.

        Example:
            >>> entry = client.directories.get_directory_entry(
            ...     directory_id=10,
            ...     entry_key=1,
            ...     fields="id,name,key"
            ... )
            >>> print(f"Entry name: {entry.name}")
        """
        cache_key = None
        if use_cache:
            cache_key = (
                f"directory_{directory_id}_entry_{entry_key}_{fields or 'default'}"
            )

            cached = self._cache.get(cache_key)
            if cached is not None:
                return cached

        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields

        response = self._client._request(
            "GET", f"/directory/{directory_id}/entry/{entry_key}", params=params
        )
        entry = DirectoryEntry(**response.get("entry", {}))

        if cache_key:
            self._cache.set(cache_key, entry)

        return entry

    def clear_cache(self, directory_id: int | None = None) -> None:
        """
        Clear cache for directory entries.

        Args:
            directory_id: Directory ID to clear cache for.
                         If None, clears all directory cache.
        """
        if directory_id is None:
            # Clear all directory-related cache entries
            keys_to_remove = [
                key
                for key in self._cache.get_cache_keys()
                if key.startswith("directory_")
            ]
            for key in keys_to_remove:
                self._cache.clear(key)
        else:
            # Clear cache for specific directory
            keys_to_remove = [
                key
                for key in self._cache.get_cache_keys()
                if key.startswith(f"directory_{directory_id}_")
            ]
            for key in keys_to_remove:
                self._cache.clear(key)
