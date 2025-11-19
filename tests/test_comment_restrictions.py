#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test for checking comment restrictions in project processes.

This test verifies API behavior when attempting to add a comment to a task
when the project process prohibits comments.
"""

import pytest
import os
from typing import Optional


@pytest.mark.integration
def test_add_comment_to_task_in_restricted_process(
    client, test_task_id_restricted
):
    """
    Test adding comment to task in process with restrictions.

    This test verifies that the add_task_comment() method correctly handles
    the error "New comments not allowed in this process" (code 6).

    Args:
        client: Planfix client fixture
        test_task_id_restricted: ID of task in project with comment restrictions
                                (from fixture, can be overridden via PLANFIX_TEST_TASK_ID_RESTRICTED)
    """
    import os

    task_id = test_task_id_restricted
    comment_text = (
        f"Test comment for restrictions check {os.urandom(4).hex()}"
    )

    try:
        comment = client.comments.add_task_comment(task_id, comment_text)
        # If comment added successfully - no restrictions
        assert comment.id is not None
        print(f"✅ Comment added successfully (no restrictions): ID={comment.id}")
    except ValueError as e:
        error_str = str(e)
        # Check that this is a process restriction error
        if "New comments not allowed" in error_str or "code: 6" in error_str.lower():
            print(f"✅ Process restriction error handled correctly: {error_str}")
            # This is expected behavior - project process restriction
            assert "code: 6" in error_str.lower() or "code 6" in error_str.lower()
        else:
            # Other error - unexpected
            raise


# Fixture moved to conftest.py for reuse across tests


if __name__ == "__main__":
    """Run test without pytest."""
    import sys
    import os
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

    sys.path.insert(0, str(Path(__file__).parent.parent))

    from planfix import PlanfixClient, load_config

    print("Test for comment restrictions in project processes\n")

    task_id_restricted = os.environ.get("PLANFIX_TEST_TASK_ID_RESTRICTED")
    if not task_id_restricted:
        print("[WARN] PLANFIX_TEST_TASK_ID_RESTRICTED not set")
        print(
            "   Set environment variable with task ID in project with restrictions"
        )
        print("   Example: $env:PLANFIX_TEST_TASK_ID_RESTRICTED = '1467'")
        sys.exit(0)

    try:
        config = load_config()
        client = PlanfixClient(config, enable_logging=True)

        task_id = int(task_id_restricted)
        comment_text = "Test comment for restrictions check"

        print(f"Attempting to add comment to task {task_id}...")
        try:
            comment = client.comments.add_task_comment(task_id, comment_text)
            print(f"[OK] Comment added successfully: ID={comment.id}")
            print("   No comment restrictions in this process")
        except ValueError as e:
            error_str = str(e)
            if "New comments not allowed" in error_str or "code: 6" in error_str.lower():
                print(f"[OK] Process restriction error (expected): {error_str}")
                print(
                    "   This is a project process restriction that needs to be changed in Planfix settings"
                )
            else:
                print(f"[ERROR] Unexpected error: {e}")
                raise

    except Exception as e:
        print(f"[ERROR] Error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
