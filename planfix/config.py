#!/usr/bin/env python
"""
Module for working with Planfix API configuration.
"""

import json
from pathlib import Path
from typing import Any


def load_config(config_path: str | None = None) -> dict[str, Any]:
    """
    Load configuration from JSON file.

    Args:
        config_path: Path to configuration file. If not specified, 'config.json'
                     is used in the module directory.

    Returns:
        Dictionary with configuration.

    Raises:
        FileNotFoundError: If configuration file is not found.
        json.JSONDecodeError: If file contains invalid JSON.
    """
    if config_path is None:
        # Look for config.json in project directory
        project_root = Path(__file__).parent.parent
        config_path = project_root / "config.json"
    else:
        config_path = Path(config_path)

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}\n"
            f"Copy config.sample.json to config.json and specify your API token."
        )

    with open(config_path, encoding="utf-8") as f:
        config = json.load(f)

    # Validate required fields
    required_fields = ["api_url", "api_token", "account"]
    missing_fields = [field for field in required_fields if field not in config]

    if missing_fields:
        raise ValueError(
            f"Missing required fields in configuration: {', '.join(missing_fields)}\n"
            f"Check file: {config_path}"
        )

    return config
