#!/usr/bin/env python
"""
Data models for Planfix API.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Task(BaseModel):
    """Planfix task model."""

    id: int | None = None
    name: str | None = None
    description: str | None = None
    status: dict[str, Any] | None = None
    owner: dict[str, Any] | None = None
    responsible: dict[str, Any] | None = None
    project: dict[str, Any] | None = None
    priority: str | dict[str, Any] | None = None
    custom_fields: list[dict[str, Any]] = Field(
        default_factory=list, alias="customFields"
    )

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert task to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class Comment(BaseModel):
    """Planfix comment model."""

    id: int | None = None
    description: str | None = None
    is_html: bool = Field(default=False, alias="isHtml")
    owner: dict[str, Any] | None = None
    date_time: dict[str, Any] | None = Field(default=None, alias="dateTime")
    data_tags: list[dict[str, Any]] = Field(default_factory=list, alias="dataTags")

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert comment to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class Contact(BaseModel):
    """Planfix contact model."""

    id: int | None = None
    name: str | None = None
    midname: str | None = None
    lastname: str | None = None
    email: str | None = None
    phone: str | None = None
    template: dict[str, Any] | None = None
    gender: str | None = None
    description: str | None = None
    address: str | None = None
    site: str | None = None
    additional_email_addresses: list[str] = Field(
        default_factory=list, alias="additionalEmailAddresses"
    )
    skype: str | None = None
    telegram_id: str | None = Field(default=None, alias="telegramId")
    telegram: str | None = None
    facebook: str | None = None
    instagram: str | None = None
    vk: str | None = None
    position: str | None = None
    group: dict[str, Any] | None = None
    is_company: bool | None = Field(default=None, alias="isCompany")
    is_deleted: bool | None = Field(default=None, alias="isDeleted")
    birth_date: dict[str, Any] | None = Field(default=None, alias="birthDate")
    created_date: dict[str, Any] | None = Field(default=None, alias="createdDate")
    date_of_last_update: dict[str, Any] | None = Field(
        default=None, alias="dateOfLastUpdate"
    )
    supervisors: list[dict[str, Any]] = Field(default_factory=list)
    phones: list[dict[str, Any]] = Field(default_factory=list)
    companies: list[dict[str, Any]] = Field(default_factory=list)
    contacts: list[dict[str, Any]] = Field(default_factory=list)
    files: list[dict[str, Any]] = Field(default_factory=list)
    data_tags: list[dict[str, Any]] = Field(default_factory=list, alias="dataTags")
    source_object_id: str | None = Field(default=None, alias="sourceObjectId")
    source_data_version: str | None = Field(default=None, alias="sourceDataVersion")

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert contact to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class Project(BaseModel):
    """Planfix project model."""

    id: int | None = None
    name: str | None = None
    description: str | None = None
    status: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert project to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class ChecklistItem(BaseModel):
    """Planfix checklist item model."""

    id: int | None = None
    name: str | None = None
    parent: int | None = None
    is_completed: bool = Field(default=False, alias="isCompleted")

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    @field_validator("parent", mode="before")
    @classmethod
    def parse_parent(cls, v: Any) -> int | None:
        """Parse parent field - can be either a number or an object {'id': ...}."""
        if isinstance(v, dict):
            parent_id = v.get("id")
            if isinstance(parent_id, int):
                return parent_id
            return None
        if isinstance(v, int):
            return v
        return None

    def to_dict(self) -> dict[str, Any]:
        """Convert checklist item to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class DataTag(BaseModel):
    """Planfix data tag model."""

    id: int | None = None
    name: str | None = None
    description: str | None = None
    group: dict[str, Any] | None = None
    fields: list[dict[str, Any]] = Field(default_factory=list)

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert data tag to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class DataTagEntry(BaseModel):
    """Planfix data tag entry model."""

    key: int | None = None
    id: int | None = None
    data_tag: dict[str, Any] | None = Field(default=None, alias="dataTag")
    custom_field_data: list[dict[str, Any]] = Field(
        default_factory=list, alias="customFieldData"
    )

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert data tag entry to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)


class DirectoryEntry(BaseModel):
    """Planfix directory entry model."""

    id: int | None = None
    key: int | None = None
    name: str | None = None
    title: str | None = None
    is_group: bool | None = Field(default=None, alias="isGroup")
    archived: bool | None = None
    parent_key: int | None = Field(default=None, alias="parentKey")
    custom_fields: list[dict[str, Any]] = Field(
        default_factory=list, alias="customFields"
    )
    custom_field_data: list[dict[str, Any]] = Field(
        default_factory=list, alias="customFieldData"
    )

    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)

    def to_dict(self) -> dict[str, Any]:
        """Convert directory entry to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)
