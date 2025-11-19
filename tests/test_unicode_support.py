#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Tests for Unicode support in all text fields.

Tests various Unicode characters (Japanese, Chinese, and other scripts, emoji, etc.)
in all text fields of tasks, comments, contacts, and projects.
"""

import os
import sys
from typing import Any

import pytest

# Set UTF-8 encoding for Windows
if sys.platform == "win32":
    try:
        os.system("chcp 65001 >nul 2>&1")
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace") # pyright: ignore[reportAttributeAccessIssue]
            sys.stderr.reconfigure(encoding="utf-8", errors="replace") # pyright: ignore[reportAttributeAccessIssue]
        else:
            import codecs

            sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer, "replace")
            sys.stderr = codecs.getwriter("utf-8")(sys.stderr.buffer, "replace")
    except (AttributeError, ValueError, OSError):
        pass


# Unicode test string
UNICODE_TEST_STRING = "Mixed: 测试 テスト Тест 😀😃😄😁😆😅🤣😂🎉🎊"


@pytest.mark.integration
def test_task_name_unicode(client, test_project_id):
    """Test Unicode support in task name field."""
    # Test with mixed Unicode (most comprehensive)
    test_string = UNICODE_TEST_STRING
    task_data: dict[str, Any] = {
        "name": f"Unicode test: {test_string}",
        "description": "Test Unicode in task name",
    }

    if test_project_id:
        task_data["project"] = {"id": test_project_id}

    task = client.tasks.create_task(task_data)
    assert task.id is not None
    assert task.name is not None
    # Verify Unicode is preserved (at least partially)
    assert isinstance(task.name, str)
    # Check that at least some Unicode characters are present
    assert any(char in task.name for char in test_string if ord(char) > 127)


@pytest.mark.integration
def test_task_description_unicode(client, test_project_id):
    """Test Unicode support in task description field."""
    description_text = UNICODE_TEST_STRING

    task_data: dict[str, Any] = {
        "name": "Unicode test: task description",
        "description": description_text,
    }

    if test_project_id:
        task_data["project"] = {"id": test_project_id}

    task = client.tasks.create_task(task_data)
    assert task.id is not None
    assert task.description is not None
    # Check that at least some Unicode characters are preserved
    assert UNICODE_TEST_STRING in (task.description or "")


@pytest.mark.integration
def test_comment_text_unicode(client, test_task_id):
    """Test Unicode support in comment text field."""
    # Test with mixed Unicode string
    comment_text = f"Unicode test comment: {UNICODE_TEST_STRING}"
    comment = client.comments.add_task_comment(test_task_id, comment_text)
    assert comment.id is not None
    assert comment.description is not None
    # Verify Unicode is preserved (at least partially)
    assert isinstance(comment.description, str)
    # Check that at least some Unicode characters are present
    assert any(char in comment.description for char in comment_text if ord(char) > 127)


@pytest.mark.integration
def test_comment_html_unicode(client, test_task_id):
    """Test Unicode support in HTML comment."""
    html_comment = f"<p>Unicode test: {UNICODE_TEST_STRING}</p>"
    comment = client.comments.add_task_comment(test_task_id, html_comment)
    assert comment.id is not None
    assert comment.description is not None
    # HTML may be escaped, but Unicode should be preserved
    assert any(
        char in comment.description for char in UNICODE_TEST_STRING if ord(char) > 127
    )


@pytest.mark.integration
def test_contact_name_unicode(client, test_contact_id):
    """Test Unicode support in contact name fields."""
    # Note: Contact creation is not implemented in client yet
    # This test verifies that we can retrieve contacts with Unicode in names
    # and that Unicode is preserved when reading contact data
    contact = client.contacts.get_contact(test_contact_id)
    assert contact.id == test_contact_id
    # Verify that contact name can contain Unicode (if it does)
    if contact.name:
        assert isinstance(contact.name, str)
        # If contact has Unicode in name, verify it's preserved
        # This is a read-only test - we can't create contacts yet


@pytest.mark.integration
def test_update_task_unicode(client, test_task_id):
    """Test Unicode support when updating task."""
    update_data = {
        "name": f"Updated: {UNICODE_TEST_STRING}",
        "description": f"Updated description: {UNICODE_TEST_STRING}",
    }
    task = client.tasks.update_task(test_task_id, update_data, silent=True)
    assert task.id == test_task_id
    assert task.name is not None
    assert UNICODE_TEST_STRING in (task.name or "")


@pytest.mark.integration
def test_update_comment_unicode(client, test_task_id):
    """Test Unicode support when updating comment."""
    # Create comment first
    comment = client.comments.add_task_comment(test_task_id, "Initial comment")
    comment_id = comment.id

    # Update with Unicode
    updated_text = f"Updated: {UNICODE_TEST_STRING}"
    updated_comment = client.comments.update_task_comment(
        test_task_id, comment_id, updated_text
    )
    assert updated_comment.id == comment_id
    assert updated_comment.description is not None
    assert any(
        char in updated_comment.description
        for char in UNICODE_TEST_STRING
        if ord(char) > 127
    )


@pytest.mark.integration
def test_checklist_item_unicode(client, test_task_id):
    """Test Unicode support in checklist items (if API supports creating them)."""
    # Note: Creating checklist items is not implemented in client yet
    # This test would require create_checklist_item method
    # For now, we test getting checklist with Unicode in item names
    checklist = client.tasks.get_task_checklist(test_task_id, page_size=10)
    assert isinstance(checklist, list)
    # If checklist items exist, check that Unicode is preserved
    for item in checklist:
        if hasattr(item, "name") and item.name:
            # Just verify that we can retrieve items with Unicode
            assert isinstance(item.name, str)


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-m", "integration"])
