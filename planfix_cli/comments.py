#!/usr/bin/env python
"""
CLI utility for working with Planfix comments.
"""

import argparse
import json
import sys

from planfix import PlanfixClient, load_config


def get_comments(args: argparse.Namespace) -> None:
    """Get list of comments for a task."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        comments = client.comments.get_task_comments(
            args.task_id,
            offset=args.offset,
            page_size=args.page_size,
            fields=args.fields,
        )
        result = [comment.to_dict() for comment in comments]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def parse_comment_text_file(file_path: str) -> str:
    """
    Parse markdown file with comment text.

    File format:
    ```markdown
    # Comment text

    Comment text here
    ```

    Args:
        file_path: Path to markdown file.

    Returns:
        Comment text.
    """
    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError as err:
        raise FileNotFoundError(f"File not found: {file_path}") from err
    except UnicodeDecodeError as err:
        raise ValueError(
            f"File encoding error: {file_path}. File must be UTF-8 without BOM."
        ) from err

    # Remove markdown header if present
    lines = content.split("\n")
    # Skip first line if it's a markdown header (# Comment text)
    if lines and lines[0].strip().startswith("#"):
        lines = lines[1:]

    # Join remaining lines
    text = "\n".join(lines).strip()
    return text


def add_comment(args: argparse.Namespace) -> None:
    """Add comment to task."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    # Get comment text
    comment_text = None

    # If text file is specified, read from it
    if args.text_file:
        try:
            comment_text = parse_comment_text_file(args.text_file)
        except Exception as e:
            print(f"Error reading text file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        comment_text = args.text

    if not comment_text:
        print("Error: Comment text not specified", file=sys.stderr)
        print("Use --text-file or text parameter", file=sys.stderr)
        sys.exit(1)

    try:
        comment = client.comments.add_task_comment(args.task_id, comment_text)
        print(json.dumps(comment.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def update_comment(args: argparse.Namespace) -> None:
    """Update comment."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        comment = client.comments.update_task_comment(
            args.task_id, args.comment_id, args.text
        )
        print(json.dumps(comment.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def get_comment(args: argparse.Namespace) -> None:
    """Get comment by ID."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        comment = client.comments.get_comment(args.comment_id, fields=args.fields)
        print(json.dumps(comment.to_dict(), ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def delete_comment(args: argparse.Namespace) -> None:
    """Delete comment."""
    config = load_config(args.config)
    client = PlanfixClient(config)

    try:
        client.comments.delete_comment(args.comment_id)
        print(json.dumps({"status": "deleted", "comment_id": args.comment_id}))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="CLI utility for working with Planfix comments",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--config",
        type=str,
        default="config.json",
        help="Path to configuration file (default: config.json)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # list command
    list_parser = subparsers.add_parser("list", help="Get list of comments for a task")
    list_parser.add_argument("task_id", type=int, help="Task ID")
    list_parser.add_argument(
        "--offset", type=int, default=0, help="Offset for pagination"
    )
    list_parser.add_argument(
        "--page-size", type=int, default=100, help="Page size (maximum 100)"
    )
    list_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, dateTime, type, fromType, description, task, project, "
            "contact, owner, isDeleted, isPinned, isHidden, isNotRead, recipients, "
            "reminders, dataTags, files, changeTaskStartDate, changeTaskExpectDate, "
            "changeStatus, sourceObjectId, sourceDataVersion. "
            "Default: id,description,owner,dateTime. "
            "See docs/REST_API_COMPLETE_REFERENCE.md for full list."
        ),
    )
    list_parser.set_defaults(func=get_comments)

    # add command
    add_parser = subparsers.add_parser("add", help="Add comment to task")
    add_parser.add_argument("task_id", type=int, help="Task ID")
    add_parser.add_argument("text", type=str, nargs="?", help="Comment text")
    add_parser.add_argument(
        "--text-file",
        type=str,
        help="Path to markdown file with comment text (UTF-8 without BOM)",
    )
    add_parser.add_argument(
        "--html",
        action="store_true",
        help="[DEPRECATED] HTML is supported by default. Pass HTML directly in text.",
    )
    add_parser.set_defaults(func=add_comment)

    # update command
    update_parser = subparsers.add_parser("update", help="Update comment")
    update_parser.add_argument("task_id", type=int, help="Task ID")
    update_parser.add_argument("comment_id", type=int, help="Comment ID")
    update_parser.add_argument("text", type=str, help="New comment text")
    update_parser.set_defaults(func=update_comment)

    # get command
    get_parser = subparsers.add_parser("get", help="Get comment by ID")
    get_parser.add_argument("comment_id", type=int, help="Comment ID")
    get_parser.add_argument(
        "--fields",
        type=str,
        help=(
            "Fields to return (comma-separated). "
            "System fields: id, dateTime, type, fromType, description, task, project, "
            "contact, owner, isDeleted, isPinned, isHidden, isNotRead, recipients, "
            "reminders, dataTags, files, changeTaskStartDate, changeTaskExpectDate, "
            "changeStatus, sourceObjectId, sourceDataVersion. "
            "Default: id,description,owner,dateTime. "
            "See docs/REST_API_COMPLETE_REFERENCE.md for full list."
        ),
    )
    get_parser.set_defaults(func=get_comment)

    # delete command
    delete_parser = subparsers.add_parser("delete", help="Delete comment")
    delete_parser.add_argument("comment_id", type=int, help="Comment ID")
    delete_parser.set_defaults(func=delete_comment)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
