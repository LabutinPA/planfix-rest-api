#!/usr/bin/env python
"""
Setup test data for integration tests.

Creates test tasks, comments, and other data in project 1470 "MCP Server Tests".
This script can be run before tests to ensure test data exists.
"""

import os
import sys
from pathlib import Path

# Set UTF-8 encoding for Windows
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

# Test project ID: MCP Server Tests (sandbox)
TEST_PROJECT_ID = 1470


def create_test_task(client: PlanfixClient, name: str, description: str = "") -> int:
    """Create a test task and return its ID."""
    task_data = {
        "name": name,
        "description": description or f"Test task: {name}",
        "project": {"id": TEST_PROJECT_ID},
    }
    task = client.tasks.create_task(task_data)
    return task.id


def create_test_comment(client: PlanfixClient, task_id: int, text: str) -> int:
    """Create a test comment and return its ID."""
    comment = client.comments.add_task_comment(task_id, text)
    return comment.id


def main():
    """Setup test data for integration tests."""
    print("=" * 60)
    print("Setting up test data for Planfix API Client tests")
    print(f"Test Project: {TEST_PROJECT_ID} (MCP Server Tests)")
    print("=" * 60)
    print()

    try:
        config = load_config()
        client = PlanfixClient(config, enable_logging=False)

        # Verify project exists
        print(f"Verifying test project {TEST_PROJECT_ID}...")
        try:
            project = client.projects.get_project(TEST_PROJECT_ID)
            print(f"✅ Project found: {project.name}")
        except Exception as e:
            print(f"❌ Error accessing project {TEST_PROJECT_ID}: {e}")
            print("Please ensure the project exists and you have access to it.")
            return 1

        # Create test tasks
        print("\nCreating test tasks...")
        test_tasks = []

        # Task 1: Basic test task
        task1_id = create_test_task(
            client,
            "Test Task for Integration Tests",
            "This task is used for integration tests. It can be modified or deleted.",
        )
        test_tasks.append(task1_id)
        print(f"  ✅ Created task {task1_id}: Test Task for Integration Tests")

        # Task 2: Task with Unicode
        task2_id = create_test_task(
            client,
            "Unicode Test Task: 测试 テスト Тест 😀",
            "Task with Unicode characters for testing.",
        )
        test_tasks.append(task2_id)
        print(f"  ✅ Created task {task2_id}: Unicode Test Task")

        # Task 3: Task for comment tests
        task3_id = create_test_task(
            client,
            "Comment Test Task",
            "This task is used for comment-related tests.",
        )
        test_tasks.append(task3_id)
        print(f"  ✅ Created task {task3_id}: Comment Test Task")

        # Add comments to task 3
        print("\nCreating test comments...")
        comment1_id = create_test_comment(
            client, task3_id, "Test comment for integration tests"
        )
        print(f"  ✅ Created comment {comment1_id}")

        comment2_id = create_test_comment(
            client, task3_id, "Unicode comment: 测试 テスト Тест 😀"
        )
        print(f"  ✅ Created comment {comment2_id}")

        # Summary
        print("\n" + "=" * 60)
        print("Test data setup complete!")
        print("=" * 60)
        print(f"\nTest Project ID: {TEST_PROJECT_ID}")
        print(f"Test Tasks Created: {len(test_tasks)}")
        print(f"  - Task {test_tasks[0]}: Test Task for Integration Tests")
        print(f"  - Task {test_tasks[1]}: Unicode Test Task")
        print(f"  - Task {test_tasks[2]}: Comment Test Task")
        print("\nTest Comments Created: 2")
        print(f"  - Comment {comment1_id}: Basic test comment")
        print(f"  - Comment {comment2_id}: Unicode test comment")
        print("\nYou can now run tests:")
        print("  pytest tests/test_integration.py -v -m integration")
        print("\nOr set environment variables:")
        print(f"  $env:PLANFIX_TEST_TASK_ID = '{test_tasks[0]}'")
        print(f"  $env:PLANFIX_TEST_PROJECT_ID = '{TEST_PROJECT_ID}'")
        print("  $env:PLANFIX_TEST_CONTACT_ID = '<contact_id>'")

        return 0

    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback

        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
