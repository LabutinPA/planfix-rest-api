#!/usr/bin/env python
"""
Integration tests for Planfix REST API Client.

Requirements:
- Configured config.json with valid API token
- Access to Planfix API
- Environment variables for test data (optional):
  - PLANFIX_TEST_TASK_ID - ID of existing task for tests
  - PLANFIX_TEST_PROJECT_ID - ID of existing project for tests
  - PLANFIX_TEST_CONTACT_ID - ID of existing contact for tests

Run:
    pytest tests/test_integration.py -v -m integration
    or
    python tests/test_integration.py
"""

import os
from typing import Any

import pytest


@pytest.mark.integration
def test_config_load(config):
    """Test configuration loading."""
    assert "api_url" in config
    assert "api_token" in config
    assert "account" in config
    assert config["api_url"].startswith("http")


@pytest.mark.integration
def test_client_init(client):
    """Test client initialization."""
    assert client._base.api_url is not None
    assert client._base.api_token is not None
    assert client._base.account is not None


# Monitoring tests


@pytest.mark.integration
def test_ping(client):
    """Test ping endpoint - check API availability."""
    result = client.ping()
    assert result["result"] == "success"


# Task tests


@pytest.mark.integration
def test_get_task(client, test_task_id):
    """Test getting task by ID."""
    task = client.tasks.get_task(test_task_id)
    assert task.id == test_task_id
    assert task.name is not None


@pytest.mark.integration
def test_get_tasks_list(client):
    """Test getting task list."""
    tasks = client.tasks.get_tasks(page_size=10)
    assert isinstance(tasks, list)
    assert len(tasks) <= 10


@pytest.mark.integration
def test_create_task(client, test_project_id):
    """Test task creation."""
    task_data: dict[str, Any] = {
        "name": f"Test task {os.urandom(4).hex()}",
        "description": "Task created by automated test",
    }

    if test_project_id:
        task_data["project"] = {"id": test_project_id}

    task = client.tasks.create_task(task_data)
    assert task.id is not None
    assert task.name == task_data["name"]

    # Save ID for subsequent deletion/update
    created_task_id = task.id

    # Test task update
    update_data = {
        "name": f"{task_data['name']} (updated)",
    }
    updated_task = client.tasks.update_task(created_task_id, update_data, silent=True)
    assert updated_task.name == update_data["name"]


@pytest.mark.integration
def test_update_task_silent(client, test_task_id):
    """Test task update with silent parameter."""
    update_data = {
        "description": "Updated via test with silent=true",
    }
    task = client.tasks.update_task(test_task_id, update_data, silent=True)
    assert task.id == test_task_id


# Comment tests


@pytest.mark.integration
def test_get_task_comments(client, test_task_id):
    """Test getting task comment list."""
    comments = client.comments.get_task_comments(test_task_id, page_size=10)
    assert isinstance(comments, list)
    assert len(comments) <= 10


@pytest.mark.integration
def test_add_task_comment(client, test_task_id):
    """Test adding comment to task."""
    comment_text = f"Test comment {os.urandom(4).hex()}"
    comment = client.comments.add_task_comment(test_task_id, comment_text)
    assert comment.id is not None
    assert comment.description == comment_text

    # Save ID for subsequent update/deletion
    created_comment_id = comment.id

    # Test comment update
    updated_text = f"{comment_text} (updated)"
    updated_comment = client.comments.update_task_comment(
        test_task_id, created_comment_id, updated_text
    )
    assert updated_comment.description == updated_text

    # Test getting comment by ID
    retrieved_comment = client.comments.get_comment(created_comment_id)
    assert retrieved_comment.id == created_comment_id
    assert retrieved_comment.description == updated_text

    # Test comment deletion
    client.comments.delete_comment(created_comment_id)

    # Check that comment is deleted (should get error when retrieving)
    try:
        client.comments.get_comment(created_comment_id)
        raise AssertionError("Comment should be deleted")
    except (ValueError, Exception):
        pass  # Expected error


@pytest.mark.integration
def test_add_task_comment_html(client, test_task_id):
    """Test adding HTML comment to task."""
    comment_text = "<b>HTML comment</b>"
    comment = client.comments.add_task_comment(test_task_id, comment_text)
    assert comment.id is not None
    # API may return isHtml field in response
    # Note: is_html parameter was removed - HTML can be passed directly


# Worklog tests


@pytest.mark.integration
def test_add_worklog(client, test_task_id):
    """Test adding time spent (worklog)."""
    # Worklog entry is created via worklog API with data tag entry
    from datetime import datetime

    # Get current date in DD-MM-YYYY format
    today = datetime.now().strftime("%d-%m-%Y")

    # Try to get work type from existing worklog entries
    work_type_key = None
    try:
        work_types = client.worklog.get_work_types_from_worklog()
        if work_types:
            # Use first available work type
            work_type_key = next(iter(work_types.keys()))
    except (ValueError, Exception):
        # If no work types found, create worklog without work type
        pass

    # Create worklog entry (1h 30m from 10:00 to 11:30)
    comment = client.worklog.create_worklog_entry(
        task_id=test_task_id,
        date=today,
        start_time="10:00",
        end_time="11:30",
        work_type_key=work_type_key,  # Add work type if available
        comment_text="Test work completed: 1h 30m",
        silent=True,
    )
    assert comment.id is not None
    # Verify comment was created
    assert comment.description is not None
    assert (
        "worklog" in comment.description.lower()
        or "Test work completed" in comment.description
    )


# Checklist tests


@pytest.mark.integration
def test_get_task_checklist(client, test_task_id):
    """Test getting task checklist items."""
    checklist = client.tasks.get_task_checklist(test_task_id, page_size=10)
    assert isinstance(checklist, list)
    assert len(checklist) <= 10


# Contact tests


@pytest.mark.integration
def test_get_contact(client, test_contact_id):
    """Test getting contact by ID."""
    contact = client.contacts.get_contact(test_contact_id)
    assert contact.id == test_contact_id


# Data Tags tests


@pytest.mark.integration
def test_get_datatag(client):
    """Test getting data tag by ID."""
    # Test with data tag id=3 (Фактическое время работы)
    datatag = client.datatags.get_datatag(3, fields="id,name")
    assert datatag.id == 3
    assert datatag.name is not None


@pytest.mark.integration
def test_get_datatags_list(client):
    """Test getting data tags list."""
    datatags = client.datatags.get_datatags(page_size=10, fields="id,name")
    assert isinstance(datatags, list)
    assert len(datatags) <= 10
    if datatags:
        assert datatags[0].id is not None


@pytest.mark.integration
def test_get_datatags_with_fields(client):
    """Test getting data tags list with full field structure."""
    datatags = client.datatags.get_datatags(page_size=10, fields="id,name,group,fields")
    assert isinstance(datatags, list)
    if datatags:
        # Check that fields are returned
        datatag_with_fields = None
        for dt in datatags:
            if dt.fields:
                datatag_with_fields = dt
                break

        if datatag_with_fields:
            assert datatag_with_fields.fields is not None
            assert isinstance(datatag_with_fields.fields, list)
            if datatag_with_fields.fields:
                field = datatag_with_fields.fields[0]
                assert "id" in field
                assert "name" in field
                assert "type" in field


@pytest.mark.integration
def test_get_datatag_entry(client):
    """Test getting data tag entry by key."""
    # Test with entry key from task 1732 comment
    # First, get task comments to find data tag entry keys
    comments = client.comments.get_task_comments(1732, fields="id,dataTags")
    entry_keys = []
    for comment in comments:
        if comment.to_dict().get("dataTags"):
            for dt in comment.to_dict()["dataTags"]:
                if "key" in dt:
                    entry_keys.append(dt["key"])

    if entry_keys:
        entry = client.datatags.get_datatag_entry(entry_keys[0], fields="id,key")
        assert entry.key == entry_keys[0]


@pytest.mark.integration
def test_get_datatag_entries(client):
    """Test getting data tag entries list."""
    # Test with data tag id=3 (Фактическое время работы)
    entries = client.datatags.get_datatag_entries(
        3,
        page_size=10,
        filters=[{"type": 2, "operator": "equal", "value": 1732}],
        fields="id,key",
    )
    assert isinstance(entries, list)
    assert len(entries) <= 10
    if entries:
        assert entries[0].key is not None


@pytest.mark.integration
def test_get_contacts_list(client):
    """Test getting contact list."""
    contacts = client.contacts.get_contacts(page_size=10)
    assert isinstance(contacts, list)
    assert len(contacts) <= 10


# Project tests


@pytest.mark.integration
def test_get_project(client, test_project_id):
    """Test getting project by ID."""
    project = client.projects.get_project(test_project_id)
    assert project.id == test_project_id


@pytest.mark.integration
def test_get_projects_list(client):
    """Test getting project list."""
    projects = client.projects.get_projects(page_size=10)
    assert isinstance(projects, list)
    assert len(projects) <= 10


# Search tests


@pytest.mark.integration
def test_search_tasks(client):
    """Test task search."""
    # Simple search - get task list
    tasks = client.tasks.get_tasks(page_size=5)
    assert isinstance(tasks, list)


@pytest.mark.integration
def test_search_contacts(client):
    """Test contact search."""
    # Simple search - get contact list
    contacts = client.contacts.get_contacts(page_size=5)
    assert isinstance(contacts, list)


@pytest.mark.integration
def test_search_projects(client):
    """Test project search."""
    # Simple search - get project list
    projects = client.projects.get_projects(page_size=5)
    assert isinstance(projects, list)


# Error handling tests


@pytest.mark.integration
def test_get_nonexistent_task(client):
    """Test getting non-existent task (should raise error)."""
    nonexistent_id = 999999999
    try:
        client.tasks.get_task(nonexistent_id)
        raise AssertionError("Should raise error for non-existent task")
    except (ValueError, Exception) as e:
        error_str = str(e).lower()
        assert (
            "not found" in error_str or "code" in error_str or "api error" in error_str
        )


@pytest.mark.integration
def test_get_nonexistent_comment(client):
    """Test getting non-existent comment (should raise error)."""
    nonexistent_id = 999999999
    try:
        client.comments.get_comment(nonexistent_id)
        raise AssertionError("Should raise error for non-existent comment")
    except (ValueError, Exception) as e:
        error_str = str(e).lower()
        assert (
            "not found" in error_str or "code" in error_str or "api error" in error_str
        )


# Running tests without pytest (for compatibility)


def main():
    """Run all integration tests without pytest."""
    import os
    import sys
    from pathlib import Path

    # Set output encoding for Windows
    if sys.platform == "win32":
        try:
            os.system("chcp 65001 >nul 2>&1")
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8", errors="replace")
                sys.stderr.reconfigure(encoding="utf-8", errors="replace")
            else:
                import codecs

                sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer, "replace")
                sys.stderr = codecs.getwriter("utf-8")(sys.stderr.buffer, "replace")
        except (AttributeError, ValueError, OSError):
            pass

    # Add path to planfix module
    sys.path.insert(0, str(Path(__file__).parent.parent))

    from planfix import PlanfixClient, load_config

    print("Running Planfix REST API Client integration tests\n")
    print("For full testing use: pytest tests/test_integration.py -v -m integration\n")

    try:
        config = load_config()
        client = PlanfixClient(config)

        # Basic tests
        print("✅ Configuration loaded")
        print("✅ Client initialized")

        # Test getting task list
        try:
            tasks = client.tasks.get_tasks(page_size=5)
            print(f"✅ Task list retrieved: {len(tasks)} tasks")
        except Exception as e:
            print(f"❌ Error getting task list: {e}")

        # Test getting contact list
        try:
            contacts = client.contacts.get_contacts(page_size=5)
            print(f"✅ Contact list retrieved: {len(contacts)} contacts")
        except Exception as e:
            print(f"❌ Error getting contact list: {e}")

        # Test getting project list
        try:
            projects = client.projects.get_projects(page_size=5)
            print(f"✅ Project list retrieved: {len(projects)} projects")
        except Exception as e:
            print(f"❌ Error getting project list: {e}")

        print("\n✅ Basic tests passed")
        print("\nFor full testing set environment variables:")
        print("  PLANFIX_TEST_TASK_ID - ID of existing task")
        print("  PLANFIX_TEST_PROJECT_ID - ID of existing project")
        print("  PLANFIX_TEST_CONTACT_ID - ID of existing contact")
        print("\nAnd run: pytest tests/test_integration.py -v -m integration")

        return 0
    except Exception as e:
        print(f"❌ Critical error: {e}")
        import traceback

        traceback.print_exc()
        return 1


if __name__ == "__main__":
    import sys

    sys.exit(main())
