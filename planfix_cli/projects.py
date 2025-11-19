#!/usr/bin/env python
"""
CLI utility for working with Planfix projects (read-only).

Note: Client limitation - Planfix API supports project creation/update,
but these methods are not implemented in this client.
"""

import argparse
import json
import sys

from planfix import PlanfixClient, load_config


def get_project(args: argparse.Namespace) -> None:
    """Get project by ID."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        project = client.projects.get_project(args.project_id, fields=args.fields)
        print(json.dumps(project.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def list_projects(args: argparse.Namespace) -> None:
    """Get project list."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    filters = None
    if args.filters:
        filters = json.loads(args.filters)

    try:
        projects = client.projects.get_projects(
            offset=args.offset,
            page_size=args.page_size,
            filters=filters,
            fields=args.fields,
        )
        result = [project.to_dict() for project in projects]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    """Main function."""
    parser = argparse.ArgumentParser(
        description=(
            "CLI utility for working with Planfix projects "
            "(read-only, client limitation)"
        ),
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
    get_parser = subparsers.add_parser("get", help="Get project by ID")
    get_parser.add_argument("project_id", type=int, help="Project ID")
    get_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, name, description, status, owner, parent, template, "
            "group, counterparty, startDate, endDate, hiddenForEmployees, "
            "hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, "
            "participants, auditors, clientManagers, isDeleted, sourceObjectId, "
            "sourceDataVersion. Can also include custom field IDs (numeric). "
            "See docs/api-reference.md for full list."
        ),
    )
    get_parser.set_defaults(func=get_project)

    # list command
    list_parser = subparsers.add_parser("list", help="Get project list")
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
            "See docs/USAGE_EXAMPLES.md for examples."
        ),
    )
    list_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, name, description, status, owner, parent, template, "
            "group, counterparty, startDate, endDate, hiddenForEmployees, "
            "hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, "
            "participants, auditors, clientManagers, isDeleted, sourceObjectId, "
            "sourceDataVersion. Can also include custom field IDs (numeric). "
            "See docs/api-reference.md for full list."
        ),
    )
    list_parser.set_defaults(func=list_projects)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
