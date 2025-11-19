#!/usr/bin/env python
"""
Contacts API for Planfix REST API.
"""

from typing import Any

from .base import BasePlanfixClient
from .constants import MAX_PAGE_SIZE
from .models import Contact


class ContactsAPI:
    """API for working with contacts."""

    def __init__(self, base_client: BasePlanfixClient):
        """
        Initialize Contacts API.

        Args:
            base_client: Base Planfix client instance.
        """
        self._client = base_client

    def get_contact(self, contact_id: int, fields: str | None = None) -> Contact:
        """
        Get contact by ID.

        Args:
            contact_id: Contact ID.
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, template, object, name, midname,
                   lastname, gender, description, address, site, email,
                   additionalEmailAddresses, skype, telegramId, telegram, facebook,
                   instagram, vk, position, group, isCompany, isDeleted, birthDate,
                   dateOfLastUpdate, supervisors, phones, companies, contacts, files,
                   sourceObjectId, sourceDataVersion.
                   Can also include custom field identifiers (numeric IDs).
                   If not specified, returns common fields (id, name, midname, lastname,
                   email, phones, position, group, companies).

        Returns:
            Contact object.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = fields
        else:
            # Default fields if not specified
            # Include common fields: id, name, midname, lastname, email,
            # phones, position, group, companies
            params["fields"] = (
                "id,name,midname,lastname,email,phones,position,group,companies"
            )
        response = self._client._request("GET", f"/contact/{contact_id}", params=params)
        return Contact(**response.get("contact", {}))

    def get_contacts(
        self,
        offset: int = 0,
        page_size: int = MAX_PAGE_SIZE,
        filters: list[dict[str, Any]] | None = None,
        fields: str | None = None,
    ) -> list[Contact]:
        """
        Get list of contacts.

        Args:
            offset: Offset for pagination.
            page_size: Page size (maximum 100).
            filters: List of filter dictionaries. Each filter is a dict with keys:
                    - 'type' (int): Filter type
                    - 'operator' (str): Operator ('equal', 'like', 'greater',
                      'less', etc.)
                    - 'value': Filter value
            fields: Fields to return (comma-separated).
                   Can contain system field names: id, template, object, name, midname,
                   lastname, gender, description, address, site, email,
                   additionalEmailAddresses, skype, telegramId, telegram, facebook,
                   instagram, vk, position, group, isCompany, isDeleted, birthDate,
                   dateOfLastUpdate, supervisors, phones, companies, contacts, files,
                   sourceObjectId, sourceDataVersion.
                   Can also include custom field identifiers (numeric IDs).
                   If not specified, only contact ID is returned.

        Returns:
            List of Contact objects.
        """
        data: dict[str, Any] = {
            "offset": offset,
            "pageSize": min(page_size, MAX_PAGE_SIZE),
        }
        if filters:
            data["filters"] = filters
        if fields:
            data["fields"] = fields

        response = self._client._request("POST", "/contact/list", data=data)
        contacts_data = response.get("contacts", [])
        return [Contact(**contact) for contact in contacts_data]
