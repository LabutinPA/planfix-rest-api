"""Text formatting utilities for Planfix API."""

import re


def format_text_for_planfix(text: str) -> str:
    """
    Convert plain text to HTML for Planfix.

    Replaces line breaks with HTML tags and handles basic formatting.
    For advanced formatting, pass HTML directly to API methods.

    Args:
        text: Plain text to format.

    Returns:
        HTML formatted text.

    Example:
        >>> format_text_for_planfix("Line 1\\nLine 2")
        '<p>Line 1<br>Line 2</p>'
    """
    text = text.strip()

    # Process numbered lists (1. 2. 3.)
    text = re.sub(
        r"(\d+)\.\s+(.+?)(?=\n\d+\.|\n\n|$)",
        r"<li>\2</li>",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    # Wrap consecutive <li> in <ol>
    text = re.sub(
        r"(<li>.*?</li>(?:\s*<li>.*?</li>)*)", r"<ol>\1</ol>", text, flags=re.DOTALL
    )

    # Process bullet lists (- * •)
    text = re.sub(
        r"[-•]\s+(.+?)(?=\n[-•]|\n\n|$)", r"<li>\1</li>", text, flags=re.MULTILINE
    )
    # Wrap consecutive <li> in <ul> (if not already wrapped in <ol>)
    text = re.sub(
        r"(?<!<ol>)(<li>.*?</li>(?:\s*<li>.*?</li>)*)(?!</ol>)",
        r"<ul>\1</ul>",
        text,
        flags=re.DOTALL,
    )

    # Replace double line breaks with paragraphs (process doubles first)
    text = text.replace("\n\n", "</p><p>")
    # Replace single line breaks with <br>
    text = text.replace("\n", "<br>")

    # Wrap in paragraph
    if not text.startswith("<p>"):
        text = "<p>" + text + "</p>"

    return text
