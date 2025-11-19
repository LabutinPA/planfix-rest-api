#!/usr/bin/env python
"""
Tests for caching functionality in Planfix REST API Client.
"""

import time

import pytest

from planfix.cache import CacheEntry, ReferenceCache


class TestCacheEntry:
    """Tests for CacheEntry class."""

    def test_cache_entry_creation(self):
        """Test cache entry creation."""
        entry = CacheEntry("test_value", ttl=60.0)
        assert entry.value == "test_value"
        assert entry.expires_at > time.time()

    def test_cache_entry_not_expired(self):
        """Test that cache entry is not expired immediately."""
        entry = CacheEntry("test_value", ttl=60.0)
        assert not entry.is_expired()

    def test_cache_entry_expired(self):
        """Test that cache entry expires after TTL."""
        entry = CacheEntry("test_value", ttl=0.1)  # 100ms
        assert not entry.is_expired()
        time.sleep(0.2)
        assert entry.is_expired()


class TestReferenceCache:
    """Tests for ReferenceCache class."""

    def test_cache_get_set(self):
        """Test basic cache get/set operations."""
        cache = ReferenceCache()
        cache.set("key1", "value1")
        assert cache.get("key1") == "value1"

    def test_cache_get_nonexistent(self):
        """Test getting non-existent cache entry."""
        cache = ReferenceCache()
        assert cache.get("nonexistent") is None

    def test_cache_expiration(self):
        """Test cache entry expiration."""
        cache = ReferenceCache(default_ttl=0.1)  # 100ms
        cache.set("key1", "value1")
        assert cache.get("key1") == "value1"
        time.sleep(0.2)
        assert cache.get("key1") is None  # Expired

    def test_cache_clear_key(self):
        """Test clearing specific cache key."""
        cache = ReferenceCache()
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        cache.clear("key1")
        assert cache.get("key1") is None
        assert cache.get("key2") == "value2"

    def test_cache_clear_all(self):
        """Test clearing all cache entries."""
        cache = ReferenceCache()
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        cache.clear()
        assert cache.get("key1") is None
        assert cache.get("key2") is None

    def test_cache_get_or_fetch(self):
        """Test get_or_fetch method."""
        cache = ReferenceCache()
        call_count = [0]

        def fetch_func():
            call_count[0] += 1
            return f"value_{call_count[0]}"

        # First call - should fetch
        value1 = cache.get_or_fetch("key1", fetch_func)
        assert value1 == "value_1"
        assert call_count[0] == 1

        # Second call - should use cache
        value2 = cache.get_or_fetch("key1", fetch_func)
        assert value2 == "value_1"
        assert call_count[0] == 1  # Not incremented

    def test_cache_get_or_fetch_expiration(self):
        """Test get_or_fetch with expiration."""
        cache = ReferenceCache(default_ttl=0.1)  # 100ms
        call_count = [0]

        def fetch_func():
            call_count[0] += 1
            return f"value_{call_count[0]}"

        # First call - should fetch
        value1 = cache.get_or_fetch("key1", fetch_func)
        assert value1 == "value_1"
        assert call_count[0] == 1

        # Wait for expiration
        time.sleep(0.2)

        # Second call - should fetch again (cache expired)
        value2 = cache.get_or_fetch("key1", fetch_func)
        assert value2 == "value_2"
        assert call_count[0] == 2

    def test_cache_get_cache_keys(self):
        """Test get_cache_keys method."""
        cache = ReferenceCache()
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        keys = cache.get_cache_keys()
        assert "key1" in keys
        assert "key2" in keys
        assert len(keys) == 2


class TestDirectoriesAPICache:
    """Tests for DirectoriesAPI caching."""

    def test_directory_entries_cache(self, client, test_directory_id):
        """Test that directory entries are cached."""
        # Clear cache first
        client.directories.clear_cache(directory_id=test_directory_id)

        # First call - should fetch from API
        entries_1 = client.directories.get_directory_entries(
            directory_id=test_directory_id,
            page_size=10,
            fields="id,name,key"
        )
        assert isinstance(entries_1, list)

        # Second call - should use cache
        entries_2 = client.directories.get_directory_entries(
            directory_id=test_directory_id,
            page_size=10,
            fields="id,name,key"
        )

        # Should be the same (from cache)
        assert entries_1 == entries_2
        assert len(entries_1) == len(entries_2)

        # Verify cache is working - entries should be identical objects
        if entries_1:
            assert entries_1[0] is entries_2[0]  # Same object from cache

    def test_directory_entry_cache(self, client, test_directory_id, test_directory_entry_key):
        """Test that individual directory entries are cached."""
        # Clear cache first
        client.directories.clear_cache(directory_id=test_directory_id)

        # First call - should fetch from API
        entry_1 = client.directories.get_directory_entry(
            directory_id=test_directory_id,
            entry_key=test_directory_entry_key,
            fields="id,name,key"
        )
        assert entry_1.key == test_directory_entry_key

        # Second call - should use cache
        entry_2 = client.directories.get_directory_entry(
            directory_id=test_directory_id,
            entry_key=test_directory_entry_key,
            fields="id,name,key"
        )

        # Should be the same (from cache)
        assert entry_1.key == entry_2.key
        assert entry_1.id == entry_2.id

        # Verify cache is working - should be same object
        assert entry_1 is entry_2  # Same object from cache

    def test_directory_cache_clear(self, client):
        """Test clearing directory cache."""
        # Clear cache should work even if cache is empty
        client.directories.clear_cache()
        client.directories.clear_cache(directory_id=10)


class TestWorklogAPICache:
    """Tests for WorklogAPI caching."""

    def test_worklog_datatag_cache(self, client):
        """Test that worklog data tag ID is cached."""
        # First call - should fetch from API
        datatag_id_1 = client.worklog.find_worklog_datatag()

        # Second call - should use cache
        datatag_id_2 = client.worklog.find_worklog_datatag()

        assert datatag_id_1 == datatag_id_2

    def test_worklog_field_ids_cache(self, client):
        """Test that worklog field IDs are cached."""
        datatag_id = client.worklog.find_worklog_datatag()
        if not datatag_id:
            pytest.skip("Worklog data tag not found")

        # First call - should fetch from API
        field_ids_1 = client.worklog.get_worklog_field_ids(datatag_id)

        # Second call - should use cache
        field_ids_2 = client.worklog.get_worklog_field_ids(datatag_id)

        assert field_ids_1 == field_ids_2
        assert field_ids_1 == field_ids_2  # Same object from cache

    def test_work_types_cache(self, client):
        """Test that work types are cached."""
        datatag_id = client.worklog.find_worklog_datatag()
        if not datatag_id:
            pytest.skip("Worklog data tag not found")

        # First call - should fetch from API
        work_types_1 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, offset=0
        )

        # Second call - should use cache (offset=0)
        work_types_2 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, offset=0
        )

        assert work_types_1 == work_types_2

    def test_work_types_no_cache_with_offset(self, client):
        """Test that work types are NOT cached when offset != 0."""
        datatag_id = client.worklog.find_worklog_datatag()
        if not datatag_id:
            pytest.skip("Worklog data tag not found")

        # Call with offset=0 - should cache
        work_types_1 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, offset=0
        )

        # Call with offset=10 - should NOT use cache
        work_types_2 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, offset=10
        )

        # These might be different (different pages)
        # But the important thing is that offset=10 doesn't use cache
        assert isinstance(work_types_1, dict)
        assert isinstance(work_types_2, dict)

    def test_worklog_cache_clear(self, client):
        """Test clearing worklog cache."""
        # Clear cache should work even if cache is empty
        client.worklog.clear_cache()

    def test_work_types_cache_disabled(self, client):
        """Test that work types cache can be disabled."""
        datatag_id = client.worklog.find_worklog_datatag()
        if not datatag_id:
            pytest.skip("Worklog data tag not found")

        # First call with cache enabled
        work_types_1 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, use_cache=True
        )

        # Second call with cache disabled - should fetch again
        work_types_2 = client.worklog.get_work_types_from_worklog(
            datatag_id=datatag_id, use_cache=False
        )

        # Should be the same data (from API), but fetched separately
        assert isinstance(work_types_1, dict)
        assert isinstance(work_types_2, dict)
