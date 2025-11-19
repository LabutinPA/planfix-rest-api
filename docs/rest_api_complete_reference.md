# Planfix REST API - Complete Reference

> **Source:** https://help.planfix.com/restapidocs/
> **Extracted from:** Swagger JSON (v1.3.9)
> **Last updated:** 2025-01-27

This document contains complete API reference extracted from official Planfix REST API documentation, including all fields, parameters, and examples for each endpoint.

## Table of Contents

- [Comment Endpoints](#comment-endpoints)
- [Task Endpoints](#task-endpoints)
- [Contact Endpoints](#contact-endpoints)
- [DataTag Endpoints](#datatag-endpoints)
- [Directory Endpoints](#directory-endpoints)
- [Project Endpoints](#project-endpoints)
- [Custom Field Endpoints](#custom-field-endpoints)

---

## Comment Endpoints

### GET /comment/{id}

Get comment by number.

**Parameters:**

- `id` (path, required) - Number of comment
- `fields` (query, optional) - Fields returned - system field names, comma-delimited
- `sourceId` (query, optional) - Unique identifier of external application

**Available fields for `fields` parameter:**

`id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, **`dataTags`**, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

**Default:** If not specified, returns default fields (id, description, owner, dateTime).

**Example request:**

```bash
GET /comment/4251?fields=id,description,dateTime,dataTags
```

**Example response:**

```json
{
  "result": "success",
  "comment": {
    "id": 4251,
    "dateTime": {
      "date": "01-06-2022",
      "time": "12:25",
      "datetime": "2022-06-01T12:25Z"
    },
    "description": "Text comment",
    "dataTags": [
      {
        "dataTag": {
          "id": 3,
          "name": "Фактическое время работы"
        },
        "key": 1979,
        "customFieldData": [
          {
            "field": {"id": 3},
            "value": {
              "date": "01-06-2022"
            }
          },
          {
            "field": {"id": 4},
            "value": {
              "timePeriod": {
                "from": "10:00",
                "to": "11:30"
              }
            }
          }
        ]
      }
    ]
  }
}
```

**Important:** To get data tags (analytics entries) attached to a comment, include `dataTags` in the `fields` parameter.

---

### POST /task/{id}/comments/list

Get list of comments on a task.

**Parameters:**

- `id` (path, required) - Number of task

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,description,dateTime,dataTags",
  "typeList": "Comments",
  "resultOrder": [
    {
      "field": "id",
      "direction": "Asc"
    },
    {
      "field": "dateTime",
      "direction": "Desc"
    }
  ]
}
```

**Available fields for `fields` parameter:**

Since the Swagger documentation doesn't explicitly list all fields for this endpoint, but based on the response structure and `GET /comment/{id}` endpoint, the following fields are available:

`id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, **`dataTags`**, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

**Default:** If not specified, returns default fields (id, description, owner, dateTime).

**Example response:**

```json
{
  "result": "success",
  "comments": [
    {
      "id": 1,
      "dateTime": {
        "date": "01-06-2022",
        "time": "12:25",
        "datetime": "2022-06-01T12:25Z"
      },
      "description": "Text comment",
      "owner": {
        "id": "user:2",
        "name": "Alex"
      },
      "dataTags": [
        {
          "dataTag": {
            "id": 3,
            "name": "Фактическое время работы"
          },
          "key": 1979,
          "customFieldData": [...]
        }
      ]
    }
  ]
}
```

**Important:** To get data tags (analytics entries) for each comment, include `dataTags` in the `fields` parameter of the request body.

---

### POST /contact/{id}/comments/list

Get list of comments added to a contact.

**Parameters:**

- `id` (path, required) - Number of contact

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,description,dateTime,dataTags",
  "typeList": "Comments",
  "resultOrder": [
    {
      "field": "id",
      "direction": "Asc"
    },
    {
      "field": "dateTime",
      "direction": "Desc"
    }
  ]
}
```

**Available fields for `fields` parameter:**

Same as `POST /task/{id}/comments/list`:

`id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, **`dataTags`**, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

**Important:** To get data tags (analytics entries) for each comment, include `dataTags` in the `fields` parameter of the request body.

---

## Key Findings

### Data Tags in Comments

**Critical Discovery:** The `dataTags` field is available for comment endpoints, but it was not explicitly documented in the Swagger description for list endpoints (`POST /task/{id}/comments/list` and `POST /contact/{id}/comments/list`). However:

1. ✅ `GET /comment/{id}` explicitly lists `dataTags` in the fields parameter description
2. ✅ Response examples show `dataTags` array in comment structure
3. ✅ Technical support confirmed: "For methods `/contact/{id}/comments/list` and `/comment/{id}`, you can pass `dataTags` in the `fields` parameter"

**Recommendation:** Always include `dataTags` in the `fields` parameter when you need analytics entries (data tag entries) attached to comments.

---

## Notes

- All field lists are extracted from Swagger JSON documentation
- Examples are taken from Swagger response examples
- Field names are case-sensitive
- Custom field IDs (numeric) can also be included in the `fields` parameter
- Some endpoints may have additional fields not listed in Swagger - always check response structure

---

**See also:**
- [Complete API Documentation](api_docs_complete.md) - Full extracted documentation
- [Swagger Fields Analysis](swagger_fields_summary.md) - Detailed field analysis
- [Developer Guide](developer-guide.md) - Getting started guide

