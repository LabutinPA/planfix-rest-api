#!/usr/bin/env python
"""
Caching utilities for Planfix API client.

Provides caching for reference data (directories, work types, etc.)
that changes infrequently.
"""

import time
from collections.abc import Callable
from typing import Any, TypeVar

from .constants import DEFAULT_CACHE_TTL

T = TypeVar("T")


class CacheEntry:
    """Cache entry with expiration time."""

    def __init__(self, value: T, ttl: float = DEFAULT_CACHE_TTL):
        """
        Initialize cache entry.

        Args:
            value: Cached value.
            ttl: Time to live in seconds (default: 1 hour).
        """
        self.value: T = value
        self.expires_at: float = time.time() + ttl

    def is_expired(self) -> bool:
        """
        Check if cache entry is expired.

        Returns:
            True if expired, False otherwise.
        """
        return time.time() > self.expires_at


class ReferenceCache:
    """Cache for reference data (directories, work types, etc.)."""

    def __init__(self, default_ttl: float = DEFAULT_CACHE_TTL):
        """
        Initialize reference cache.

        Args:
            default_ttl: Default time to live in seconds (default: 1 hour).
        """
        self._cache: dict[str, CacheEntry[Any]] = {}
        self.default_ttl: float = default_ttl

    def get_cache_keys(self) -> list[str]:
        """
        Get all cache keys (for use by API classes to clear specific cache entries).

        Returns:
            List of cache keys.
        """
        return list(self._cache.keys())

    def get(self, key: str) -> Any | None:
        """
        Get cached value.

        Args:
            key: Cache key.

        Returns:
            Cached value if exists and not expired, None otherwise.
        """
        entry = self._cache.get(key)
        if entry is None:
            return None
        if entry.is_expired():
            del self._cache[key]
            return None
        return entry.value

    def set(self, key: str, value: Any, ttl: float | None = None) -> None:
        """
        Set cached value.

        Args:
            key: Cache key.
            value: Value to cache.
            ttl: Time to live in seconds. If None, uses default_ttl.
        """
        if ttl is None:
            ttl = self.default_ttl
        self._cache[key] = CacheEntry(value, ttl)

    def clear(self, key: str | None = None) -> None:
        """
        Clear cache entry or all entries.

        Args:
            key: Cache key to clear. If None, clears all entries.
        """
        if key is None:
            self._cache.clear()
        else:
            self._cache.pop(key, None)

    def get_or_fetch(
        self,
        key: str,
        fetch_func: Callable[[], T],
        ttl: float | None = None,
    ) -> T:
        """
        Get cached value or fetch if not cached or expired.

        Args:
            key: Cache key.
            fetch_func: Function to fetch value if not cached.
            ttl: Time to live in seconds. If None, uses default_ttl.

        Returns:
            Cached or fetched value.
        """
        cached = self.get(key)
        if cached is not None:
            return cached
        value = fetch_func()
        self.set(key, value, ttl)
        return value
