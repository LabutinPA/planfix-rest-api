#!/usr/bin/env python
"""
Configuration and fixtures for Planfix REST API Client tests.
"""

import sys
from pathlib import Path

import pytest

# Add path to planfix module
sys.path.insert(0, str(Path(__file__).parent.parent))

from planfix import PlanfixClient, load_config


@pytest.fixture(scope="session")
def config():
    """Fixture for loading configuration."""
    return load_config()


@pytest.fixture(scope="session")
def client(config):
    """Fixture for creating Planfix client."""
    return PlanfixClient(config)


@pytest.fixture
def test_task_id(client, test_project_id):
    """
    Fixture for getting test task ID.

    If PLANFIX_TEST_TASK_ID is set, uses that.
    Otherwise, creates a new test task in project 1470.
    """
    import os

    task_id = os.environ.get("PLANFIX_TEST_TASK_ID")
    if task_id:
        return int(task_id)

    # Auto-create test task in project 1470
    import uuid

    task_data = {
        "name": f"Auto-test task {uuid.uuid4().hex[:8]}",
        "description": "Automatically created test task",
        "project": {"id": test_project_id},
    }
    task = client.tasks.create_task(task_data)
    return task.id


@pytest.fixture
def test_project_id():
    """
    Fixture for getting test project ID.

    Default: Project ID 1470 "MCP Server Tests" (sandbox for testing)
    Can be overridden via PLANFIX_TEST_PROJECT_ID environment variable.
    """
    import os

    project_id = os.environ.get("PLANFIX_TEST_PROJECT_ID")
    if project_id:
        return int(project_id)
    # Default test project: MCP Server Tests (sandbox)
    return 1470


@pytest.fixture
def test_contact_id(client):
    """
    Fixture for getting test contact ID.

    If PLANFIX_TEST_CONTACT_ID is set, uses that.
    Otherwise, tries to get first contact from contacts list.
    """
    import os

    contact_id = os.environ.get("PLANFIX_TEST_CONTACT_ID")
    if contact_id:
        return int(contact_id)

    # Try to get first contact from contacts list
    try:
        contacts = client.contacts.get_contacts(page_size=1, fields="id")
        if contacts and contacts[0].id:
            return contacts[0].id
    except Exception:
        pass

    pytest.skip("PLANFIX_TEST_CONTACT_ID is not set and no contacts found")


@pytest.fixture
def test_directory_id():
    """
    Fixture for getting test directory ID.

    Uses directory ID 10 (standard "Виды работ" / Work Types directory).
    Can be overridden via PLANFIX_TEST_DIRECTORY_ID environment variable.
    """
    import os

    directory_id = os.environ.get("PLANFIX_TEST_DIRECTORY_ID")
    if directory_id:
        return int(directory_id)
    # Default: directory ID 10 (Work Types directory)
    return 10


@pytest.fixture
def test_directory_entry_key(client, test_directory_id):
    """
    Fixture for getting test directory entry key.

    Gets first entry from test directory.
    """
    try:
        entries = client.directories.get_directory_entries(
            directory_id=test_directory_id, page_size=1, fields="id,name,key"
        )
        if entries and entries[0].key is not None:
            return entries[0].key
    except Exception:
        pass

    pytest.skip(f"Could not get directory entry from directory {test_directory_id}")


@pytest.fixture
def test_task_id_restricted(client, test_project_id):
    """
    Fixture for getting task ID in project with comment restrictions.

    If PLANFIX_TEST_TASK_ID_RESTRICTED is set, uses that.
    Otherwise, tries to find a task in test project that might have restrictions.
    """
    import os

    task_id = os.environ.get("PLANFIX_TEST_TASK_ID_RESTRICTED")
    if task_id:
        return int(task_id)

    # Try to find a task in test project
    # Note: This might not have restrictions, but at least we can test the code path
    try:
        tasks = client.tasks.get_tasks(
            filters=[{"type": 5, "operator": "equal", "value": test_project_id}],
            page_size=1,
            fields="id",
        )
        if tasks and tasks[0].id:
            return tasks[0].id
    except Exception:
        pass

    pytest.skip(
        "PLANFIX_TEST_TASK_ID_RESTRICTED is not set and no tasks found in test project"
    )
