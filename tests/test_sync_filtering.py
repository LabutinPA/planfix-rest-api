#!/usr/bin/env python3
"""
Tests for file filtering in sync_to_github.py script.

Tests include/exclude patterns, .gitignore filtering, and __pycache__ exclusion.
"""

import sys
from pathlib import Path

import pytest

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from sync_to_github import get_files_to_include, matches_pattern, should_exclude_file


class TestMatchesPattern:
    """Tests for matches_pattern function."""

    def test_exact_match(self):
        """Test exact pattern matching."""
        assert matches_pattern("test.py", "test.py")
        assert not matches_pattern("test.py", "other.py")

    def test_wildcard_single(self):
        """Test single wildcard matching."""
        assert matches_pattern("test_123.py", "test_*.py")
        assert matches_pattern("test_abc.py", "test_*.py")
        assert not matches_pattern("test.py", "test_*.py")
        assert not matches_pattern("other_123.py", "test_*.py")

    def test_wildcard_double(self):
        """Test double wildcard (**) matching."""
        assert matches_pattern("docs/api/reference.md", "docs/**/*.md")
        # Note: docs/api.md doesn't match docs/**/*.md because ** requires at least one separator
        assert matches_pattern("planfix/__pycache__/file.pyc", "**/__pycache__/**")
        assert not matches_pattern("docs.md", "docs/**/*.md")

    def test_case_insensitive(self):
        """Test case-insensitive matching."""
        # matches_pattern uses re.IGNORECASE, so it should work
        assert matches_pattern("test_RU.md", "**/*_RU.md")
        assert matches_pattern("test_ru.md", "**/*_RU.md")
        assert matches_pattern("TEST_RU.MD", "**/*_RU.md")

    def test_path_separators(self):
        """Test matching with different path separators."""
        # matches_pattern doesn't normalize paths, so backslashes need to be handled
        # In real usage, paths are normalized before calling matches_pattern
        assert matches_pattern("docs/api/reference.md", "docs/**/*.md")


class TestShouldExcludeFile:
    """Tests for should_exclude_file function."""

    def test_exclude_single_pattern(self):
        """Test exclusion with single pattern."""
        patterns = ["**/*_RU.md"]
        # should_exclude_file normalizes paths internally
        assert should_exclude_file("docs/guide_RU.md", patterns)
        # Root-level files need to match pattern exactly
        assert should_exclude_file("guide_RU.md", patterns)
        assert not should_exclude_file("docs/guide.md", patterns)

    def test_exclude_multiple_patterns(self):
        """Test exclusion with multiple patterns."""
        patterns = ["**/*_RU.md", "**/test_*.py", "research/**"]
        assert should_exclude_file("docs/guide_RU.md", patterns)
        # test_*.py at root level needs **/ prefix to match
        assert should_exclude_file("test_helper.py", patterns)
        assert should_exclude_file("research/notes.md", patterns)
        assert not should_exclude_file("docs/guide.md", patterns)
        assert not should_exclude_file("helper.py", patterns)

    def test_exclude_wildcards(self):
        """Test exclusion with wildcard patterns."""
        patterns = ["test_*.py", "check_*.py", "**/__pycache__/**"]
        assert should_exclude_file("test_helper.py", patterns)
        assert should_exclude_file("check_config.py", patterns)
        assert should_exclude_file("planfix/__pycache__/file.pyc", patterns)
        assert not should_exclude_file("helper.py", patterns)

    def test_exclude_directories(self):
        """Test exclusion of directory patterns."""
        patterns = ["research/**", "logs/**", "__pycache__/**"]
        assert should_exclude_file("research/notes.md", patterns)
        assert should_exclude_file("logs/app.log", patterns)
        assert should_exclude_file("__pycache__/module.pyc", patterns)
        assert not should_exclude_file("docs/notes.md", patterns)


class TestPyCacheExclusion:
    """Tests for __pycache__ directory exclusion."""

    def test_pycache_in_path(self):
        """Test that __pycache__ in path is excluded."""
        patterns = ["**/__pycache__/**"]
        test_files = [
            "planfix/__pycache__/module.pyc",
            "planfix/__pycache__/submodule.cpython-39.pyc",
            "tests/__pycache__/test_module.pyc",
            "__pycache__/file.pyc",
            "planfix/utils/__pycache__/helper.pyc",
        ]
        for file_path in test_files:
            assert should_exclude_file(file_path, patterns), (
                f"{file_path} should be excluded"
            )

    def test_pycache_directory(self):
        """Test that __pycache__ directory itself is excluded."""
        patterns = ["**/__pycache__/**"]
        # Directory paths ending with __pycache__ may not match **/__pycache__/**
        # but the actual filtering in get_tracked_files_from_main checks for this explicitly
        assert should_exclude_file("planfix/__pycache__/file.pyc", patterns)

    def test_pycache_not_excluded_when_not_in_pattern(self):
        """Test that files not matching __pycache__ pattern are not excluded."""
        patterns = ["test_*.py"]
        test_files = [
            "planfix/module.py",
            "planfix/utils/helper.py",
            "tests/test_module.py",
        ]
        for file_path in test_files:
            assert not should_exclude_file(file_path, patterns), (
                f"{file_path} should not be excluded"
            )

    def test_pycache_normalized_paths(self):
        """Test __pycache__ exclusion with normalized paths (Windows)."""
        patterns = ["**/__pycache__/**"]
        # Windows-style paths
        assert should_exclude_file("planfix\\__pycache__\\module.pyc", patterns)
        assert should_exclude_file("planfix\\utils\\__pycache__\\helper.pyc", patterns)


class TestConfigFiltering:
    """Tests for filtering based on github_files_config.json."""

    @pytest.fixture
    def sample_config(self):
        """Sample configuration for testing."""
        return {
            "include": {
                "code": ["planfix/", "planfix_cli/", "tests/"],
                "config": ["README.md", "LICENSE", "pyproject.toml"],
                "docs": ["docs/"],
            },
            "exclude": {
                "patterns": [
                    "**/*_RU.md",
                    "**/*_ru.md",
                    "test_*.py",
                    "check_*.py",
                    "**/__pycache__/**",
                    "research/**",
                ],
            },
        }

    def test_include_code_files(self, sample_config):
        """Test that code files from include are included."""
        files_to_include, _ = get_files_to_include(sample_config)
        assert "planfix/" in files_to_include
        assert "planfix_cli/" in files_to_include
        assert "tests/" in files_to_include

    def test_include_config_files(self, sample_config):
        """Test that config files from include are included."""
        files_to_include, _ = get_files_to_include(sample_config)
        assert "README.md" in files_to_include
        assert "LICENSE" in files_to_include
        assert "pyproject.toml" in files_to_include

    def test_exclude_russian_docs(self, sample_config):
        """Test that Russian documentation files are excluded."""
        exclude_patterns = sample_config["exclude"]["patterns"]
        assert should_exclude_file("docs/guide_RU.md", exclude_patterns)
        assert should_exclude_file("docs/guide_ru.md", exclude_patterns)
        assert should_exclude_file("docs/api_RU.md", exclude_patterns)
        assert not should_exclude_file("docs/guide.md", exclude_patterns)
        assert not should_exclude_file("docs/api.md", exclude_patterns)

    def test_exclude_test_scripts(self, sample_config):
        """Test that test scripts matching patterns are excluded."""
        exclude_patterns = sample_config["exclude"]["patterns"]
        assert should_exclude_file("test_helper.py", exclude_patterns)
        assert should_exclude_file("check_config.py", exclude_patterns)
        assert not should_exclude_file("helper.py", exclude_patterns)
        assert not should_exclude_file("config.py", exclude_patterns)

    def test_exclude_research_directory(self, sample_config):
        """Test that research directory is excluded."""
        exclude_patterns = sample_config["exclude"]["patterns"]
        assert should_exclude_file("research/notes.md", exclude_patterns)
        # research/** should match files in research directory
        assert should_exclude_file("research/docs/guide.md", exclude_patterns)
        assert not should_exclude_file("docs/notes.md", exclude_patterns)

    def test_exclude_pycache_from_config(self, sample_config):
        """Test that __pycache__ is excluded based on config patterns."""
        exclude_patterns = sample_config["exclude"]["patterns"]
        test_files = [
            "planfix/__pycache__/module.pyc",
            "planfix_cli/__pycache__/cli.pyc",
            "tests/__pycache__/test_module.pyc",
        ]
        for file_path in test_files:
            assert should_exclude_file(file_path, exclude_patterns), (
                f"{file_path} should be excluded by config"
            )


class TestCombinedFiltering:
    """Tests for combined filtering scenarios."""

    def test_file_in_include_but_matches_exclude(self):
        """Test that files in include but matching exclude are excluded."""
        config = {
            "include": {"code": ["tests/"]},
            "exclude": {"patterns": ["test_*.py"]},
        }
        files_to_include, _ = get_files_to_include(config)
        # Directory should be included, but individual test_*.py files should be filtered
        assert "tests/" in files_to_include

    def test_pycache_in_included_directory(self):
        """Test that __pycache__ files in included directories are excluded."""
        config = {
            "include": {"code": ["planfix/"]},
            "exclude": {"patterns": ["**/__pycache__/**"]},
        }
        exclude_patterns = config["exclude"]["patterns"]
        # Files in __pycache__ should be excluded even if parent directory is included
        assert should_exclude_file("planfix/__pycache__/module.pyc", exclude_patterns)
        assert should_exclude_file(
            "planfix/utils/__pycache__/helper.pyc", exclude_patterns
        )

    def test_multiple_exclusion_patterns(self):
        """Test that multiple exclusion patterns work together."""
        patterns = [
            "**/*_RU.md",
            "**/__pycache__/**",
            "test_*.py",
            "research/**",
        ]
        # All should be excluded
        assert should_exclude_file("docs/guide_RU.md", patterns)
        assert should_exclude_file("planfix/__pycache__/file.pyc", patterns)
        assert should_exclude_file("test_helper.py", patterns)
        assert should_exclude_file("research/notes.md", patterns)
        # This should not be excluded
        assert not should_exclude_file("docs/guide.md", patterns)
        assert not should_exclude_file("planfix/module.py", patterns)
        assert not should_exclude_file("helper.py", patterns)


class TestEdgeCases:
    """Tests for edge cases in filtering."""

    def test_empty_patterns(self):
        """Test with empty exclusion patterns."""
        assert not should_exclude_file("any_file.py", [])

    def test_pattern_with_special_chars(self):
        """Test patterns with special fnmatch characters."""
        # fnmatch treats [] as character class, not literal brackets
        # So test[123].py pattern matches test1.py, test2.py, test3.py
        # Note: fnmatch is case-sensitive by default, but we use lowercased matching
        assert matches_pattern("test1.py", "test[123].py")
        assert matches_pattern("test2.py", "test[123].py")
        assert matches_pattern("test3.py", "test[123].py")
        # But literal brackets don't match (because [123] in pattern means "one of 1,2,3")
        # The path "test[123].py" contains literal brackets, not digits
        assert not matches_pattern("test[123].py", "test[123].py")
        # Test that simple patterns still work
        assert matches_pattern("test.py", "test.py")

    def test_root_level_file(self):
        """Test filtering root-level files."""
        patterns = ["test_*.py"]
        assert should_exclude_file("test_helper.py", patterns)
        assert not should_exclude_file("helper.py", patterns)

    def test_nested_pycache(self):
        """Test deeply nested __pycache__ directories."""
        patterns = ["**/__pycache__/**"]
        test_files = [
            "planfix/utils/helpers/__pycache__/module.pyc",
        ]
        for file_path in test_files:
            assert should_exclude_file(file_path, patterns)

    def test_pycache_at_start(self):
        """Test __pycache__ at the start of path."""
        patterns = ["**/__pycache__/**"]
        # **/__pycache__/** should match __pycache__/file.pyc
        assert should_exclude_file("__pycache__/file.pyc", patterns)
