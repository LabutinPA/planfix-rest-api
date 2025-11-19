"""Constants and enums for Planfix API."""

from enum import IntEnum
from http import HTTPStatus


class FieldType(IntEnum):
    """Planfix custom field types."""

    LINE = 0  # Line (text input)
    NUMBER = 1  # Number
    TEXT = 2  # Text (multiline)
    DATE = 3  # Date
    CHECKBOX = 4  # Checkbox
    RADIO = 5  # Radio button
    PERIOD_OF_TIME = 6  # Period of time (time range)
    URL = 7  # URL
    EMAIL = 8  # Email
    DIRECTORY_ENTRY = 9  # Directory entry (reference to directory)
    USER = 10  # User
    CONTACT = 11  # Contact
    TASK = 12  # Task
    PROJECT = 13  # Project
    USERS_ARRAY = 14  # Users array (multiple users)
    CONTACTS_ARRAY = 15  # Contacts array
    TASKS_ARRAY = 16  # Tasks array
    PROJECTS_ARRAY = 17  # Projects array
    DATE_WITH_TIME = 20  # Date with time
    DATE_WITH_TIME_FRAME = 21  # Date with time frame
    FILE = 22  # File
    IMAGE = 23  # Image
    CALCULATED_FIELD = 24  # Calculated field
    LOCATION = 25  # Location


# API constants
MAX_PAGE_SIZE = 100  # Maximum page size for pagination
DEFAULT_CACHE_TTL = 3600.0  # Default cache TTL in seconds (1 hour)
DEFAULT_TIMEOUT = 30.0  # Default HTTP request timeout in seconds

# HTTP status codes (using standard library)
HTTP_UNAUTHORIZED = HTTPStatus.UNAUTHORIZED
