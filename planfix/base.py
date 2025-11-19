#!/usr/bin/env python
"""
Base HTTP client for Planfix REST API.
"""

import contextlib
import json
import logging
import sys
from io import TextIOWrapper
from typing import Any, TextIO

import requests

from .auth import get_auth_headers, get_auth_params
from .constants import DEFAULT_TIMEOUT, HTTP_UNAUTHORIZED

# Logger configuration
logger = logging.getLogger(__name__)


class UTF8StreamHandler(logging.StreamHandler[TextIO]):
    """
    Custom StreamHandler that ensures UTF-8 encoding for stderr output.

    This handler properly handles Unicode characters
    when writing to stderr, which is important for MCP servers and Windows.
    """

    def __init__(self, stream: TextIO | None = None) -> None:
        """
        Initialize UTF-8 stream handler.

        Args:
            stream: Stream to write to (defaults to sys.stderr).
        """
        if stream is None:
            stream = sys.stderr
        # Ensure stream uses UTF-8 encoding
        # reconfigure is available on TextIOWrapper in Python 3.7+
        if hasattr(stream, "reconfigure"):  # type: ignore[arg-type]
            with contextlib.suppress(AttributeError, ValueError):
                stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
        super().__init__(stream)

    def emit(self, record: logging.LogRecord) -> None:
        """
        Emit a log record with UTF-8 encoding.

        Args:
            record: Log record to emit.
        """
        try:
            msg = self.format(record)
            # Ensure message is encoded as UTF-8
            # msg is always str from format()
            stream = self.stream
            if isinstance(stream, TextIOWrapper) and hasattr(stream, "buffer"):  # type: ignore[arg-type]
                # For TextIOWrapper, write to buffer with UTF-8
                stream.buffer.write(msg.encode("utf-8", errors="replace"))  # type: ignore[attr-defined]
                stream.buffer.write(b"\n")  # type: ignore[attr-defined]
                stream.buffer.flush()  # type: ignore[attr-defined]
            else:
                # Fallback to standard write
                stream.write(msg)
                stream.write("\n")
                stream.flush()
        except Exception:
            self.handleError(record)


class BasePlanfixClient:
    """Base HTTP client for Planfix REST API."""

    def __init__(
        self,
        config: dict[str, Any],
        enable_logging: bool = True,
        console_logging: bool = True,
    ):
        """
        Initialize base client.

        Args:
            config: Dictionary with configuration (api_url, api_token, account).
            enable_logging: Enable logging of requests and responses (default True).
            console_logging: Enable console logging (stderr). If False, logs
                           will be written only to file. Default True.
                           Useful for MCP servers to avoid false [error]
                           marks in Cursor.
        """
        self.api_url: str = config["api_url"].rstrip("/")
        self.api_token: str = config["api_token"]
        self.account: str = config["account"]
        self.enable_logging: bool = enable_logging
        self.session: requests.Session = requests.Session()

        if self.enable_logging and not logger.handlers:
            from datetime import datetime
            from pathlib import Path

            log_dir = Path(__file__).parent.parent / "logs"
            log_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            log_file = log_dir / f"planfix_api_{timestamp}.log"

            file_handler = logging.FileHandler(log_file, encoding="utf-8")
            file_handler.setFormatter(
                logging.Formatter(
                    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
                )
            )

            logger.addHandler(file_handler)

            # UTF-8 console handler needed for correct Unicode display in Windows/MCP
            if console_logging:
                console_handler = UTF8StreamHandler()
                console_handler.setFormatter(
                    logging.Formatter(
                        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
                    )
                )
                logger.addHandler(console_handler)

            logger.setLevel(logging.INFO)

            logger.info(f"Request logging enabled. Logs are saved to: {log_file}")

    def _request(
        self,
        method: str,
        endpoint: str,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        silent: bool = False,
    ) -> dict[str, Any]:
        """
        Execute HTTP request to API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE).
            endpoint: API endpoint (e.g., '/task/12345').
            params: Request parameters (for GET requests).
            data: Request body (for POST/PUT requests).
            silent: If True, add silent=true parameter for updates
                without notifications.

        Returns:
            Dictionary with API response.

        Raises:
            requests.RequestException: On HTTP request error.
            ValueError: On API error (error code in response).
        """
        url = f"{self.api_url}{endpoint}"

        if method == "GET":
            request_params_get: dict[str, Any] = get_auth_params(self.api_token)
            if params:
                request_params_get.update(params)
            headers_get: dict[str, str] = {}
            request_params = request_params_get
            headers = headers_get
        else:
            request_params_post: dict[str, Any] = {}
            if params:
                request_params_post.update(params)
            if silent:
                request_params_post["silent"] = "true"
            headers_post: dict[str, str] = get_auth_headers(self.api_token)
            request_params = request_params_post
            headers = headers_post

        if self.enable_logging:
            logger.info("=== Planfix API Request ===")
            logger.info(f"Method: {method}")
            logger.info(f"URL: {url}")

            # Hide tokens in logs for security
            safe_params = {
                k: ("***" if "token" in k.lower() else v)
                for k, v in request_params.items()
            }
            if safe_params:
                logger.info(
                    f"Params: {json.dumps(safe_params, ensure_ascii=False, indent=2)}"
                )

            safe_headers = {
                k: ("***" if "authorization" in k.lower() else v)
                for k, v in headers.items()
            }
            if safe_headers:
                logger.info(
                    f"Headers: {json.dumps(safe_headers, ensure_ascii=False, indent=2)}"
                )

            if data:
                logger.info(f"Body: {json.dumps(data, ensure_ascii=False, indent=2)}")

        try:
            # Use timeout to prevent hanging requests
            timeout = DEFAULT_TIMEOUT
            if method == "GET":
                response = self.session.get(
                    url, params=request_params, headers=headers, timeout=timeout
                )
            elif method == "POST":
                # json parameter ensures proper Unicode serialization
                if data is not None:
                    response = self.session.post(
                        url,
                        params=request_params,
                        json=data,
                        headers=headers,
                        timeout=timeout,
                    )
                else:
                    response = self.session.post(
                        url, params=request_params, headers=headers, timeout=timeout
                    )
            elif method == "PUT":
                # json parameter ensures proper Unicode serialization
                if data is not None:
                    response = self.session.put(
                        url,
                        params=request_params,
                        json=data,
                        headers=headers,
                        timeout=timeout,
                    )
                else:
                    response = self.session.put(
                        url, params=request_params, headers=headers, timeout=timeout
                    )
            elif method == "DELETE":
                response = self.session.delete(
                    url, params=request_params, headers=headers, timeout=timeout
                )
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            if self.enable_logging:
                logger.info("=== Planfix API Response ===")
                logger.info(f"Status Code: {response.status_code}")
                try:
                    response_data = response.json()
                    response_str = json.dumps(
                        response_data, ensure_ascii=False, indent=2
                    )
                    if len(response_str) > 1000:
                        response_str = response_str[:1000] + "\n... (truncated)"
                    logger.info(f"Response: {response_str}")
                except Exception:
                    logger.info(f"Response: {response.text[:500]}")

            try:
                result = response.json()
            except Exception:
                response.raise_for_status()
                return {}

            if response.status_code == HTTP_UNAUTHORIZED:
                error_code = result.get("code", "unknown")
                error_msg = result.get("message", result.get("error", "Unauthorized"))
                raise ValueError(
                    f"Authorization error (401): {error_msg} (code: {error_code})\n"
                    f"Check:\n"
                    f"  1. API token correctness in config.json\n"
                    f"  2. Token activity in Planfix\n"
                    f"  3. Token access rights (scope)"
                )

            if "code" in result and result["code"] != 0:
                error_code = result["code"]
                error_msg = result.get(
                    "message", result.get("error", f"API error: code {error_code}")
                )

                # Error codes 1, 2 are authorization errors
                if error_code in [1, 2]:
                    raise ValueError(
                        f"Authorization error: {error_msg} (code: {error_code})\n"
                        f"Check API token in config.json"
                    )

                raise ValueError(f"API error: {error_msg} (code: {error_code})")

            response.raise_for_status()

            return result

        except requests.RequestException as e:
            if (
                hasattr(e, "response")
                and e.response is not None
                and e.response.status_code == HTTP_UNAUTHORIZED
            ):
                raise ValueError(
                    "Authorization error (401): Invalid token or token "
                    "is not active\n"
                    "Check API token in config.json"
                ) from e
            raise requests.RequestException(f"HTTP request error: {e}") from e

    def ping(self) -> dict[str, str]:
        """
        Check the availability of the REST service.

        This method checks if the Planfix REST API is available and accessible.
        Useful for health checks and connection testing.

        Returns:
            Dictionary with result status: {"result": "success"}

        Raises:
            ValueError: If API returns an error response.
        """
        response = self._request("GET", "/ping")
        return {"result": response.get("result", "success")}
