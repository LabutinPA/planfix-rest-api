#!/usr/bin/env python
"""
CLI utility for searching information in Planfix.
"""

import argparse
import json
import sys

from planfix import PlanfixClient, load_config


def search_tasks(args: argparse.Namespace) -> None:
    """Search tasks."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    filters = None
    if args.filters:
        filters = json.loads(args.filters)
    elif args.name:
        # Simple filter by name (if API supports)
        filters = [
            {
                "type": 1,  # Filter type for text field
                "operator": "equal",
                "value": args.name,
            }
        ]

    try:
        tasks = client.tasks.get_tasks(
            offset=args.offset, page_size=args.page_size, filters=filters
        )
        result = [task.to_dict() for task in tasks]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def search_contacts(args: argparse.Namespace) -> None:
    """Search contacts."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    filters = None
    if args.filters:
        filters = json.loads(args.filters)
    elif args.name:
        # Simple filter by name (if API supports)
        filters = [
            {
                "type": 1,  # Filter type for text field
                "operator": "equal",
                "value": args.name,
            }
        ]

    try:
        contacts = client.contacts.get_contacts(
            offset=args.offset, page_size=args.page_size, filters=filters
        )
        result = [contact.to_dict() for contact in contacts]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def search_projects(args: argparse.Namespace) -> None:
    """Search projects."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    filters = None
    if args.filters:
        filters = json.loads(args.filters)
    elif args.name:
        # Simple filter by name (if API supports)
        filters = [
            {
                "type": 1,  # Filter type for text field
                "operator": "equal",
                "value": args.name,
            }
        ]

    try:
        projects = client.projects.get_projects(
            offset=args.offset, page_size=args.page_size, filters=filters
        )
        result = [project.to_dict() for project in projects]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="CLI utility for searching information in Planfix",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--config",
        type=str,
        default="config.json",
        help="Path to configuration file (default: config.json)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Search commands")

    # tasks command
    tasks_parser = subparsers.add_parser("tasks", help="Search tasks")
    tasks_parser.add_argument("--name", type=str, help="Task name to search")
    tasks_parser.add_argument(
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
    tasks_parser.add_argument(
        "--offset", type=int, default=0, help="Offset for pagination"
    )
    tasks_parser.add_argument(
        "--page-size", type=int, default=100, help="Page size (maximum 100)"
    )
    tasks_parser.set_defaults(func=search_tasks)

    # contacts command
    contacts_parser = subparsers.add_parser("contacts", help="Search contacts")
    contacts_parser.add_argument("--name", type=str, help="Contact name to search")
    contacts_parser.add_argument(
        "--filters",
        type=str,
        help=(
            "JSON string with filters. Format: "
            '[{"type": 1, "operator": "like", "value": "text"}]. '
            "See docs/USAGE_EXAMPLES.md for examples."
        ),
    )
    contacts_parser.add_argument(
        "--offset", type=int, default=0, help="Offset for pagination"
    )
    contacts_parser.add_argument(
        "--page-size", type=int, default=100, help="Page size (maximum 100)"
    )
    contacts_parser.set_defaults(func=search_contacts)

    # projects command
    projects_parser = subparsers.add_parser("projects", help="Search projects")
    projects_parser.add_argument("--name", type=str, help="Project name to search")
    projects_parser.add_argument(
        "--filters",
        type=str,
        help=(
            "JSON string with filters. Format: "
            '[{"type": 1, "operator": "like", "value": "text"}]. '
            "See docs/USAGE_EXAMPLES.md for examples."
        ),
    )
    projects_parser.add_argument(
        "--offset", type=int, default=0, help="Offset for pagination"
    )
    projects_parser.add_argument(
        "--page-size", type=int, default=100, help="Page size (maximum 100)"
    )
    projects_parser.set_defaults(func=search_projects)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
