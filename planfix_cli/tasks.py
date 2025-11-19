#!/usr/bin/env python
"""
CLI utility for working with Planfix tasks.
"""

import argparse
import json
import re
import sys

from planfix import PlanfixClient, load_config


def parse_task_data_file(file_path: str) -> dict:
    """
    Parse markdown file with task data.

    File format:
    ```markdown
    # Task data

    ## Title
    Title text

    ## Description
    Description text

    ## Project (optional)
    Project ID

    ## Responsible (optional)
    Responsible ID
    ```

    Args:
        file_path: Path to markdown file.

    Returns:
        Dictionary with task data.
    """
    task_data = {}

    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError as err:
        raise FileNotFoundError(f"File not found: {file_path}") from err
    except UnicodeDecodeError as err:
        raise ValueError(
            f"File encoding error: {file_path}. File must be UTF-8 without BOM."
        ) from err

    # Parse name (title section in markdown)
    name_match = re.search(
        r"##\s*Title\s*\n(.*?)(?=\n##|\Z)", content, re.DOTALL | re.IGNORECASE
    )
    if name_match:
        name = name_match.group(1).strip()
        if name:
            task_data["name"] = name

    # Parse description
    description_match = re.search(
        r"##\s*Description\s*\n(.*?)(?=\n##|\Z)", content, re.DOTALL | re.IGNORECASE
    )
    if description_match:
        description = description_match.group(1).strip()
        if description:
            task_data["description"] = description

    # Parse project
    project_match = re.search(
        r"##\s*Project.*?\n(.*?)(?=\n##|\Z)", content, re.DOTALL | re.IGNORECASE
    )
    if project_match:
        project_str = project_match.group(1).strip()
        if project_str:
            try:
                project_id = int(project_str)
                task_data["project"] = {"id": project_id}
            except ValueError:
                pass  # Ignore if not a number

    # Parse responsible
    responsible_match = re.search(
        r"##\s*Responsible.*?\n(.*?)(?=\n##|\Z)", content, re.DOTALL | re.IGNORECASE
    )
    if responsible_match:
        responsible_str = responsible_match.group(1).strip()
        if responsible_str:
            try:
                responsible_id = int(responsible_str)
                task_data["responsible"] = {"id": responsible_id}
            except ValueError:
                pass  # Ignore if not a number

    return task_data


def get_task(args: argparse.Namespace) -> None:
    """Get task by ID."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        task = client.tasks.get_task(args.task_id, fields=args.fields)
        print(json.dumps(task.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def create_task(args: argparse.Namespace) -> None:
    """Create new task."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    task_data = {}

    # If data file is specified, read from it
    if args.data_file:
        try:
            task_data = parse_task_data_file(args.data_file)
        except Exception as e:
            print(f"Error reading data file: {e}", file=sys.stderr)
            sys.exit(1)

    # Command line parameters have priority over file
    if args.name:
        task_data["name"] = args.name
    if args.description:
        task_data["description"] = args.description
    if args.project_id:
        task_data["project"] = {"id": args.project_id}
    if args.responsible_id:
        task_data["responsible"] = {"id": args.responsible_id}
    if args.owner:
        # Parse owner format: "user:123" or "contact:456"
        if ":" in args.owner:
            owner_type, owner_id = args.owner.split(":", 1)
            task_data["owner"] = {"id": f"{owner_type}:{owner_id}"}
        else:
            # Assume it's a user ID
            task_data["owner"] = {"id": f"user:{args.owner}"}

    if not task_data:
        print("Error: No data specified for task creation", file=sys.stderr)
        print(
            "Use --data-file or command line parameters (--name, --description, etc.)",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        task = client.tasks.create_task(task_data)
        print(json.dumps(task.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def update_task(args: argparse.Namespace) -> None:
    """Update task."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    task_data = {}

    # If data file is specified, read from it
    if args.data_file:
        try:
            task_data = parse_task_data_file(args.data_file)
        except Exception as e:
            print(f"Error reading data file: {e}", file=sys.stderr)
            sys.exit(1)

    # Command line parameters have priority over file
    if args.name:
        task_data["name"] = args.name
    if args.description:
        task_data["description"] = args.description
    if args.project_id:
        task_data["project"] = {"id": args.project_id}
    if args.responsible_id:
        task_data["responsible"] = {"id": args.responsible_id}

    if not task_data:
        print("Error: No data specified for task update", file=sys.stderr)
        print(
            "Use --data-file or command line parameters (--name, --description, etc.)",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        task = client.tasks.update_task(args.task_id, task_data, silent=args.silent)
        print(json.dumps(task.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def list_tasks(args: argparse.Namespace) -> None:
    """Get task list."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    filters = None
    if args.filters:
        filters = json.loads(args.filters)

    try:
        tasks = client.tasks.get_tasks(
            offset=args.offset,
            page_size=args.page_size,
            filters=filters,
            fields=args.fields,
        )
        result = [task.to_dict() for task in tasks]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="CLI utility for working with Planfix tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--config",
        type=str,
        default="config.json",
        help="Path to configuration file (default: config.json)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # get command
    get_parser = subparsers.add_parser("get", help="Get task by ID")
    get_parser.add_argument("task_id", type=int, help="Task ID")
    get_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, name, description, priority, status, processId, "
            "resultChecking, type, assigner, parent, object, template, project, "
            "counterparty, dateTime, startDateTime, endDateTime, hasStartDate, "
            "hasEndDate, hasStartTime, hasEndTime, delayedTillDate, "
            "actualCompletionDate, dateOfLastUpdate, duration, durationUnit, "
            "durationType, overdue, closeToDeadLine, notAcceptedInTime, "
            "inFavorites, isSummary, isSequential, assignees, participants, "
            "auditors, recurrence, isDeleted, files, dataTags, sourceObjectId, "
            "sourceDataVersion. Can also include custom field IDs (numeric). "
            "Default: id,name,description,project,status,priority. "
            "See docs/api-reference.md for full list."
        ),
    )
    get_parser.set_defaults(func=get_task)

    # create command
    create_parser = subparsers.add_parser("create", help="Create new task")
    create_parser.add_argument(
        "--data-file",
        type=str,
        help="Path to markdown file with task data (UTF-8 without BOM)",
    )
    create_parser.add_argument("--name", type=str, help="Task name")
    create_parser.add_argument("--description", type=str, help="Task description")
    create_parser.add_argument("--project-id", type=int, help="Project ID")
    create_parser.add_argument("--responsible-id", type=int, help="Responsible ID")
    create_parser.add_argument(
        "--owner",
        type=str,
        help=(
            "Task owner (format: 'user:123' or 'contact:456'). "
            "If not specified, uses authenticated user."
        ),
    )
    create_parser.set_defaults(func=create_task)

    # update command
    update_parser = subparsers.add_parser("update", help="Update task")
    update_parser.add_argument("task_id", type=int, help="Task ID")
    update_parser.add_argument(
        "--data-file",
        type=str,
        help="Path to markdown file with task data (UTF-8 without BOM)",
    )
    update_parser.add_argument("--name", type=str, help="Task name")
    update_parser.add_argument("--description", type=str, help="Task description")
    update_parser.add_argument("--project-id", type=int, help="Project ID")
    update_parser.add_argument("--responsible-id", type=int, help="Responsible ID")
    update_parser.add_argument(
        "--silent", action="store_true", help="Update without notifications"
    )
    update_parser.set_defaults(func=update_task)

    # list command
    list_parser = subparsers.add_parser("list", help="Get task list")
    list_parser.add_argument(
        "--offset", type=int, default=0, help="Offset for pagination"
    )
    list_parser.add_argument(
        "--page-size", type=int, default=100, help="Page size (maximum 100)"
    )
    list_parser.add_argument(
        "--filters",
        type=str,
        help=(
            "JSON string with filters. Format: "
            '[{"type": 1, "operator": "like", "value": "text"}]. '
            "Filter types: 1=task name, 5=project, etc. "
            "Operators: equal, like, greater, less. "
            "See docs/USAGE_EXAMPLES.md for examples."
        ),
    )
    list_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, name, description, priority, status, processId, "
            "resultChecking, type, assigner, parent, object, template, project, "
            "counterparty, dateTime, startDateTime, endDateTime, hasStartDate, "
            "hasEndDate, hasStartTime, hasEndTime, delayedTillDate, "
            "actualCompletionDate, dateOfLastUpdate, duration, durationUnit, "
            "durationType, overdue, closeToDeadLine, notAcceptedInTime, "
            "inFavorites, isSummary, isSequential, assignees, participants, "
            "auditors, recurrence, isDeleted, files, dataTags, sourceObjectId, "
            "sourceDataVersion. Can also include custom field IDs (numeric). "
            "Default: only task ID is returned. "
            "See docs/api-reference.md for full list."
        ),
    )
    list_parser.set_defaults(func=list_tasks)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
