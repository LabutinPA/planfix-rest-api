# Planfix REST API - Local Documentation

> **Source:** [Official Planfix REST API Documentation](https://planfix.com/help/REST_API)
> **Specification:** [https://help.planfix.com/restapidocs/](https://help.planfix.com/restapidocs/)

## 📋 Table of Contents

1. [General Information](#general-information)
2. [Authentication](#authentication)
3. [API Limitations](#api-limitations)
4. [Error Codes](#error-codes)
5. [Endpoints](#endpoints)
   - [Tasks](#tasks)
   - [Comments](#comments)
   - [Contacts](#contacts)
   - [Projects](#projects)
   - [Data tag Operations](#data-tag-operations)
   - [File Operations](#file-operations)
   - [Employee Operations](#employee-operations)
   - [Directory Operations](#directory-operations)
   - [Process Operations](#process-operations)
   - [Report Operations](#report-operations)
   - [Object Operations](#object-operations)
   - [Custom field Operations](#custom-field-operations)
   - [Monitoring](#monitoring)
6. [HTML Formatting](#html-formatting)
7. [Custom Field Types](#custom-field-types)
8. [Complex Filters](#complex-filters)
9. [File Operations](#file-operations)
10. [Silent Mode (No Notifications)](#silent-mode-no-notifications)

---

## General Information

**Planfix REST API** is a set of interfaces for accessing Planfix account data via HTTP protocol and JSON data format.

### Use Cases

- Creating custom applications or services based on Planfix
- Developing extensions to Planfix core functionality
- Import/export data between Planfix and other systems
- Organizing notifications about tasks and actions
- Porting services to other platforms (including mobile)
- Creating services for analytical information

### Important Limitations

- API access is available only for **paid or premium accounts**
- REST API functionality is not complete and is gradually expanding

---

## Authentication

### Obtaining Token

Authorization tokens are created in:
**Account Management** → **API Access** → **REST API**

Tokens can be limited to specific access levels (scope).

### Using Token

**For POST/PUT/DELETE requests:**
```
Authorization: Bearer <token>
```

**For GET requests:**
Token is passed as parameter: `access_token=<token>`

### API Endpoint

```
https://your-account.planfix.com/rest/
```

---

## API Limitations

### Request Limits

Depending on the tariff plan:
- **20,000** requests per day (basic plan)
- **50,000** requests per day (extended plan)
- **100,000** requests per day (premium plan)

### Rate Limit

- **1 request per second**

### Result Limit

- **100 records** per request for methods returning lists

---

## Error Codes

### General Errors

| Code | Description |
|------|-------------|
| 0 | Unknown error |
| 1 | Invalid token |
| 2 | Token is not active |
| 5 | Access to this method is forbidden for scope |
| 6 | Access to this method/object is forbidden for user |
| 10 | Account blocked for spam |
| 11 | Account frozen |
| 16 | User inactive |
| 20 | Subscription not paid |
| 21 | API usage unavailable for free account |
| 22 | Daily REST API request limit exceeded |
| 23 | Account contact limit reached |
| 30 | Invalid JSON format |
| 40 | Missing required method parameter |
| 41 | Invalid parameter value |

### Task Errors

| Code | Description |
|------|-------------|
| 1000 | Task does not exist |
| 1001 | Error adding task |
| 1002 | Error updating task |

### Contact Errors

| Code | Description |
|------|-------------|
| 2000 | Contact does not exist |
| 2001 | Error adding contact |
| 2002 | Error updating data |
| 2003 | Contact email not set (when granting access) |
| 2004 | Invalid email format |
| 2005 | Email is not unique |
| 2006 | Contact name not filled |

### Project Errors

| Code | Description |
|------|-------------|
| 3000 | Project does not exist |
| 3001 | Error adding project |
| 3002 | Error updating project |

### Comment Errors

| Code | Description |
|------|-------------|
| 5000 | Comment does not exist |
| 5001 | Error adding comment |
| 5002 | Error updating comment data |

### Error Response Format

```json
{
  "code": 1000,
  "message": "Task does not exist"
}
```

---

## Endpoints

### Tasks

#### GET /task/{id}
Get task by number

This method lets you get a task by number

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`
- `fields` (query, optional) - Fields returned - custom field identifiers, system field names, comma-delimited. *Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, actualCompletionDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, dataTags, sourceObjectId, sourceDataVersion
  - Type: `string`
  - Default: If not specified, returns common fields (id, name, description, project, status, priority)
  - Example: `fields=id,name,description,101,115`
- `sourceId` (query, optional) - Unique identifier of external application
  - Type: `string`

**Response:**

```json
{
  "result": "success",
  "task": "{"id": "10; name=Task name"}"
}
```

#### POST /task/
Create a new task.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request Body:**

```json
{
  "name": "New task name",
  "description": "Task description"
}
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```

#### POST /task/{id}
Update task by number

This method lets you update a task by number

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

**Request Body:**

```json
{
  "name": "New task name"
}
```

**Headers:**
```
Authorization: Bearer <token>
#### POST /task/list
Get list of tasks

This method lets you get a list of tasks

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**Parameters:**
- `fields` (request body, optional) - Fields returned - custom field identifiers, system field names, comma-delimited.
  *Possible for system fields:* id, name, description, priority, status, processId, resultChecking,
  type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime,
  endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate,
  actualCompletionDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue,
  closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees,
  participants, auditors, recurrence, isDeleted, files, dataTags, sourceObjectId, sourceDataVersion.
  Default: If not specified, only task ID is returned.
- `filters` (request body, optional) - List of filter dictionaries. Each filter is a dict with keys:
  - `type` (int): Filter type (e.g., 1 for task name, 5 for project)
  - `operator` (str): Operator ('equal', 'like', 'greater', 'less', etc.)
  - `value`: Filter value

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error"
}
```

This method lets you get a list of all task templates

**Parameters:**
#### GET /task/recurring
Get a list of recurring tasks
#### POST /task/{id}/datatags/
Add data tag entry as new comment

This method lets you add data tag entry as new comment

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`

**Request Body:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    "{"customFieldData": "System.Object[]"}"
  ]
}
```
#### POST /task/{id}/datatags/{commentId}
Add a data tag entry to an existing comment

This method lets you add a data tag entry to an existing comment

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`
- `commentId` (path) - Number of comment
  - Type: `integer`

**Request Body:**
#### GET /task/{id}/files
Get task files

This method lets you get task files

**Parameters:**

#### GET /task/templates
Get list of task templates

This method lets you get a list of all task templates

**Parameters:**
#### POST /task/filters
Get list task filters

This method lets you get list task filters

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
#### POST /task/{id}/checklist/list
Get task checklist items

This method lets you get task checklist items

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**


  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```

  - Type: `string`
- `fields` (query, optional) - Fields returned - custom field identifiers, system field names, comma-delimited. *Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, sourceObjectId, sourceDataVersion
  - Type: `string`

**Response:**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


```json
{
  "result": "success",
  "files": " "
}
```

    "@{customFieldData=System.Object[]}"
  ]
}
```

**Headers:**
```
Authorization: Bearer <token>
#### POST /task/{id}/comments/
Add comment

This method lets you add a new comment to a task

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

**Request Body:**

```json
{
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2",
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "dateTime": {
    "date": "12-06-2022",
    "time": "12:15",
    "datetime": "2022-06-12T12:15Z"
  },
  "description": "New comment text",
  "owner": {
    "id": "contact:10"
  },
  "isPinned": true,
  "isHidden": false,
  "recipients": {
    "users": "",
    "groups": "",
    "roles": "auditor assigner"
  }
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```

#### POST /task/{id}/comments/list
Get task comments

This method lets you get a list of comments on a task

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,description,recipients",
  "typeList": "Comments"
}
```

**Parameters:**
- `fields` (request body, optional) - Fields returned - system field names, comma-delimited.
  *Possible for system fields:* id, dateTime, type, fromType, description, task, project,
  contact, owner, isDeleted, isPinned, isHidden, isNotRead, recipients, reminders, dataTags,
  files, changeTaskStartDate, changeTaskExpectDate, changeStatus, sourceObjectId, sourceDataVersion.
  Default: If not specified, returns default fields (id, description, owner, dateTime).

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "comments": [
    {
      "id": 12345,
      "description": "Comment text",
      "owner": {
        "id": "contact:10"
      },
      "dateTime": {
        "date": "12-06-2022",
        "time": "12:15",
        "datetime": "2022-06-12T12:15Z"
      }
    }
  ]
}
```

#### POST /task/{id}/comments/{commentId}
Updating comments

This method lets you update a comment

**Parameters:**

- `id` (path) - Number of task
  - Type: `integer`
- `commentId` (path) - Number of comment
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

**Request Body:**

```json
{
  "description": "Text updated",
  "isPinned": true,
  "recipients": {
    "users": "",
    "groups": ""
  },
  "files": [
    "{"id": "115234"}"
  ]
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```

**Response:**
```json
{
  "comment": {
    "id": 12345,
    "text": "Updated comment text",
    ...
  }
}
#### GET /comment/{id}
Get comment by number

This method lets you get a comment by number

**Parameters:**

- `id` (path) - Number of comment
  - Type: `string`
- `fields` (query, optional) - Fields returned - system field names, comma-delimited. *Possible for system fields:* id, dateTime, type, fromType, description, task, project, contact, owner, isDeleted, isPinned, isHidden, isNotRead, recipients, reminders, dataTags, files, changeTaskStartDate, changeTaskExpectDate, changeStatus, sourceObjectId, sourceDataVersion
  - Type: `string`
  - Default: If not specified, returns default fields (id, description, owner, dateTime)
  - Example: `fields=description,dateTime,10`
- `sourceId` (query, optional) - Unique identifier of external application
  - Type: `string`

    "isHtml": false,
#### DELETE /comment/{id}
Delete comment

This method lets you delete a comment by number

**Parameters:**

- `id` (path) - Number of comment
  - Type: `string`

**Headers:**
```
Authorization: Bearer <token>
```

Authorization: Bearer <token>
```

- `id` (path) - Contact ID
- `access_token` (query) - Authorization token
- `fields` (query, optional) - Fields to return. Can contain:
  - System field names separated by comma
  - Custom field identifiers (numeric IDs)
  - Combination of system and custom fields separated by comma

**System Fields Available:**
- `id` - Contact ID
- `template` - Contact template
#### GET /contact/{id}
Get contact by number

This method lets you get a contact or company by number

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`
- `fields` (query, optional) - Fields returned - custom field identifiers, system field names, comma-delimited. *Possible for system fields:* id, template, name, midname, lastname, gender, description, address, site, email, additionalEmailAddresses, skype, telegramId, telegram, facebook, instagram, vk, position, group, isCompany, isDeleted, birthDate, createdDate, dateOfLastUpdate, supervisors, phones, companies, contacts, files, dataTags, sourceObjectId, sourceDataVersion
  - Type: `string`
  - Example: `fields=id,name,midname,lastname,description,10`
- `sourceId` (query, optional) - Unique identifier of external application
  - Type: `string`

**Response:**

```json
{
  "result": "success",
  "contact": "{"id": "12; name=Ivan; midname=Ivanovich"}"
}
```

}
```

#### POST /contact/
Create contact or company.

**Headers:**
```
#### POST /contact/{id}
Update contact by number

This method lets you update a contact or company by number

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

#### POST /contact/list
Get list of contacts and companies

This method lets you get a list of contacts and companies

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,description",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
#### POST /contact/import
Import contact list

This method lets you import a list of companies or contacts into Planfix

**Request Body:**

```json
{
#### POST /contact/{id}/comments/list
Get list of comments added to contact

This method lets you get a list of comments added to a contact

**Parameters:**

- `id` (path) - Number of contact
#### POST /contact/{id}/comments/
Add comment

This method lets you add a new comment to a contact

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`

**Request Body:**

```json
{
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2",
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "dateTime": {
    "date": "12-06-2022",
    "time": "12:15",
    "datetime": "2022-06-12T12:15Z"
  },
  "description": "New comment text",
  "owner": {
    "id": "user:1"
#### POST /contact/{id}/datatags/
Add a data tag entry with a new comment

This method lets you add a data tag entry with a new comment

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`

**Request Body:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    "{"customFieldData": "System.Object[]"}"
  ]
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "keys": "11 12",
  "commentId": 1523
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```


**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "comments": ""
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error, not valid JSON: reason"
}
```

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`
#### POST /contact/{id}/comments/{commentId}
Update comment

This method lets you update a comment

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`
- `commentId` (path) - Number of comment
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

**Request Body:**

```json
{
  "description": "New text",
  "isPinned": true,
  "recipients": {
    "users": "",
    "groups": ""
  },
  "files": [
    "{"id": "115234"}"
  ]
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```

    "@{number=89643752416; type=1}"
  ],
  "companies": [],
  "contacts": [],
  "customFieldData": []
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```


- `id` (path) - Number of contact
  - Type: `string`
- `commentId` (path) - Number of comment
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`
#### POST /contact/{id}/datatags/{commentId}
Add a data tag entry to an existing comment

This method lets you add a data tag entry to an existing comment

**Parameters:**

- `id` (path) - Number of contact
  - Type: `string`
- `commentId` (path) - Number of comment
  - Type: `integer`

**Request Body:**
#### GET /contact/{id}/files
Get contact files

This method lets you get contatc files

**Parameters:**

#### GET /contact/templates
Get list of contact or company templates

This method lets you get a list of all contact or company templates

**Parameters:**
#### GET /contact/groups
Get list of contact groups

This method lets you get a list of all company groups

**Parameters:**
#### POST /contact/filters
Get list contact filters

This method lets you get list contact filters

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

#### GET /project/{id}
Get project by number

This method lets you get a project by number

**Parameters:**

- `id` (path) - Number of project
  - Type: `integer`
- `fields` (query, optional) - Fields returned - custom field identifiers, system field names, comma-delimited. *Possible for system fields:* id, name, description, status, owner, parent, template, group, counterparty, startDate, endDate, hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, participants, auditors, clientManagers, isDeleted, sourceObjectId, sourceDataVersion
  - Type: `string`
  - Example: `fields=id,name,description,10`


**Response:**

```json
{
#### POST /project/{id}
Update project by number

This method lets you update the project data by number

**Parameters:**

- `id` (path) - Number of project
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

#### POST /project/list
Get list of projects

This method lets you get a list of projects

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    "{"type": "5001; operator=equal; value=My project"}"
  ],
  "fields": "id,name,description"
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "string",
  "projects": ""
}
```

  "result": "success",
  "keys": "11 12"
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
#### POST /project/
Create project

This method lets you create a new project

**Request Body:**

```json
{
#### GET /project/{id}/files
Get project files

This method lets you get project files

**Parameters:**

#### GET /project/templates
Get list of project templates

This method lets you get a list of all project templates

**Parameters:**
#### GET /project/groups
Get list of project groups

This method lets you get a list of project groups

**Parameters:**

- `fields` (query, optional) - Fields returned - system field names, comma-delimited. *Possible for system fields:* id, name
  - Type: `string`
  - Example: `fields=id,name`

**Response:**

```json
{
  "result": "success",
  "groups": ""
}
```

  - Type: `string`
- `fields` (query, optional) - Fields returned - custom field identifiers, system field names, comma-delimited. *Possible for system fields:* id, name, description, status, owner, parent, template, group, counterparty, startDate, endDate, hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, participants, auditors, clientManagers, isDeleted, sourceObjectId, sourceDataVersion
  - Type: `string`

**Response:**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


**Response:**

```json
{
  "result": "success",
  "files": " "
}
```

  },
  "template": {
    "id": 1
  },
  "group": {
    "id": 5
  },
  "counterparty": {
    "id": "contact:3"
  },
  "assignees": {
    "users": "",
    "groups": ""
  },
  "participants": {
    "users": " "
  },
  "clientManagers": {
    "users": ""
  },
  "customFieldData": []
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```


**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```

  },
  "isPinned": true,
  "isHidden": false,
  "recipients": {
    "users": "",
    "groups": ""
  }
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 1
}
```


**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "comments": ""
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
#### GET /file/{id}
Get file by identifier

This method lets you get a file by its ID

**Parameters:**

#### POST /file/{id}
Update file

This method lets you update a file name

**Parameters:**

- `id` (path) - File identifier
  - Type: `integer`

**Request Body:**

#### DELETE /file/{id}
Delete file

This method lets you delete a file by its ID

**Parameters:**

- `id` (path) - File identifier
  - Type: `integer`

**Headers:**
#### GET /file/{id}/download
Download file

This method lets you download file

**Parameters:**

#### POST /file/{id}/attach/task
Attach file to task

This method lets you attach file to target task

**Parameters:**

- `id` (path) - File identifier
  - Type: `integer`
- `id` (query, required) - Number of task
  - Type: `integer`

#### POST /file/{id}/attach/contact
Attach file to contact

This method lets you attach file to target contact

**Parameters:**

- `id` (path) - File identifier
  - Type: `integer`
- `id` (query, required) - Number of contact
  - Type: `integer`

#### POST /file/{id}/attach/project
Attach file to project

This method lets you attach file to target project

**Parameters:**

- `id` (path) - File identifier
  - Type: `integer`
- `id` (query, required) - Number of project
  - Type: `integer`

#### POST /file/
Upload file

This method lets you upload file to Planfix

**Parameters:**

- `targetType` (query, optional) - Defines the type of entity the uploaded file is associated with.
  - Type: `string`
#### POST /file/from-url/
Upload file by link

This method lets you upload a file to Planfix using a link

**Parameters:**

- `targetType` (query, optional) - Defines the type of entity the uploaded file is associated with.
  - Type: `string`
  - Possible values: `task`, `directory`

**Request Body:**

#### GET /datatag/{id}
Get data tag by identifier

This method lets you get a data tag by its ID

**Parameters:**

#### POST /datatag/list
Get data tags

This method lets you get a list of data tags

**Request Body:**

```json
{
#### GET /datatag/entry/{key}
Get data tag entry

This method lets you get a data tag entry by key

**Parameters:**

#### POST /datatag/entry/{key}
Update data tag entry

This method lets you update a data tag entry

**Parameters:**

- `key` (path) - Key of the data tag entry
  - Type: `integer`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

#### DELETE /datatag/entry/{key}
Delete data tag entry

This method lets you delete a data tag entry by key

**Parameters:**

- `key` (path) - Key of the data tag entry
  - Type: `integer`

**Headers:**
#### POST /datatag/{id}/entry/list
Get list of data tag entries

This method lets you get a list of data tag entries

**Parameters:**

- `id` (path) - Identifier of data tag
  - Type: `integer`

**Request Body:**

```json
{
  "offset": 0,
  "pageSize": 100,
#### GET /user/{id}
Get employee by number

This method lets you get an employee by number

**Parameters:**

#### POST /user/{id}
Update employee by number

This method lets you update an employee by number

**Parameters:**

- `id` (path) - Number of employee
  - Type: `string`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`

#### POST /user/list
Get list of employees

This method lets you get a list of employees

**Request Body:**

```json
{
#### POST /user/
Create employee

This method lets you create a new employee

**Request Body:**

```json
{
#### GET /user/positions
Get list of employee positions

This method lets you get a list of employee positions

**Parameters:**
#### GET /user/groups
Get list of employee groups

This method lets you get a list of employee groups

**Parameters:**

- `fields` (query, optional) - Fields returned - system field names, comma-delimited. *Possible for system fields:* id, name
  - Type: `string`
  - Example: `fields=id,name`
#### GET /directory/{id}
Get directory by identifier

This method lets you get a directory from its ID

**Parameters:**

#### POST /directory/list
Get list of directories

This method lets you get a list of directories

**Request Body:**

```json
{
#### POST /directory/{id}/entry/
Add directory entry

This method lets you add a directory entry

**Parameters:**

- `id` (path) - Directory identifier
  - Type: `integer`

**Request Body:**

#### GET /directory/{id}/entry/{key}
Get directory entry

This method lets you geta directory entry by its key

**Parameters:**

- `id` (path) - Directory identifier
#### POST /directory/{id}/entry/{key}
Update directory entry

This method lets you update a directory entry

**Parameters:**

- `key` (path) - Key of the directory entry
  - Type: `integer`
- `id` (path) - Directory identifier
  - Type: `string`
- `silent` (query, optional) - Silent mode
  - Type: `boolean`
#### DELETE /directory/{id}/entry/{key}
Delete directory entry

This method lets you delete a directory entry by key

**Parameters:**

- `key` (path) - Key of the directory entry
  - Type: `integer`
- `id` (path) - Directory identifier
  - Type: `string`

#### POST /directory/{id}/entry/list
Get list of directory entries

This method lets you to get a list of directory entries

**Parameters:**

- `id` (path) - Directory identifier
  - Type: `string`

**Request Body:**

#### GET /directory/groups
Get list of directory groups

This method lets you get a list of directory groups

**Parameters:**
#### POST /directory/{id}/filters
Get list directory entries filters

This method lets you get list directory entries filters

**Parameters:**

- `id` (path) - Directory identifier
  - Type: `string`

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

#### GET /process/task
Get list of task processes

This method lets you get a list of task processes

**Parameters:**
#### GET /process/task/{id}/statuses
Get list of task statuses for process

This method lets you get a list of task statuses for process

**Parameters:**

#### GET /process/contact
Get list of contact processes

This method lets you get a list of contact processes

**Parameters:**

- `fields` (query, optional) - Fields returned - system field names, comma-delimited. *Possible for system fields:* id, name
  - Type: `string`
  - Example: `fields=id,name`
#### GET /report/{id}
Get report by identifier

This method lets you get a report by its ID

**Parameters:**

#### POST /report/list
Get list of reports

This method lets you get a list of reports

**Request Body:**

```json
{
#### POST /report/{id}/save/list
Get list of saved reports

This method lets you get a list of saved reports

**Parameters:**

- `id` (path) - Report identifier
  - Type: `integer`

**Request Body:**

#### POST /report/{id}/save/{saveId}/data
Get data from saved report

This method lets you get data from a saved report

**Parameters:**

- `id` (path) - Report identifier
  - Type: `integer`
- `saveId` (path) - Saved report identifier
  - Type: `integer`
- `chunk` (query, optional) - Index of chunk from saved report data
  - Type: `integer`
#### POST /report/{id}/generate
Generate report

This method lets you generate a report

**Parameters:**

- `id` (path) - Report identifier
  - Type: `integer`

**Headers:**
```
#### GET /report/status/{requestId}
Check report status and get saved report by request identifier

This method allows you to check the status of a report generation request. If the report is completed, it also returns the saved report data.

**Parameters:**

- `requestId` (path) - Request identifier
  - Type: `string`

**Response:**
#### GET /object/{id}
Get object by number

This method lets you get a object by number

**Parameters:**

#### POST /object/list
Get list of objects

This method lets you get a list of objects

**Request Body:**

```json
{
#### GET /object/{id}/statuses
Get list of task statuses for object

This method lets you get a list of task statuses for object

**Parameters:**

- `id` (path) - Number of object
  - Type: `integer`
- `fields` (query, optional) - Fields returned - system field names, comma-delimited. *Possible for system fields:* id, name, color, isActive, hasDeadline, isAppliedIndividually, texts
  - Type: `string`
#### GET /customfield/type
Get a list of a custom field types

This method lets you get a list of custom field types

**Response:**
#### GET /customfield/datatag/{id}
Get list of custom fields for data tag

This method lets you get a list of custom fields for data tag

**Parameters:**

#### GET /customfield/directory/{id}
Get list of custom fields for directory

This method lets you get a list of custom fields for directory

**Parameters:**

#### GET /customfield/main
Get list of custom main fields

This method lets you get a list of custom main fields

**Parameters:**
#### POST /customfield/main/
Create a custom main field

This method lets you create a custom main field

**Request Body:**

```json
{
#### POST /customfield/main/{id}
Update a custom main field

This method lets you update a custom main field

**Parameters:**

- `id` (path) - Main field identifier
  - Type: `string`

**Request Body:**

#### GET /customfield/task
Get list of custom task fields

This method lets you get a list of custom task fields

**Parameters:**
#### GET /customfield/task/{id}
Get list of custom fields for task

This method lets you get a list of custom fields for task

**Parameters:**

#### POST /customfield/task/
Create a custom field for task

This method lets you create a custom field for task

**Request Body:**

```json
{
#### GET /customfield/group/task
Get a list of a custom task fields set

This method lets you get a list of custom task fields sets

**Response:**
#### POST /customfield/group/task/
Create a custom fields set for task

This method lets you create a custom fields set for task

**Request Body:**

```json
{
#### GET /customfield/contact
Get a list of a custom contact fields

This method lets you get a list of custom contact and company fields

**Parameters:**
#### GET /customfield/contact/{id}
Get a list of a custom fields for contact

This method lets you get a list of custom fields for contact or company

**Parameters:**

#### POST /customfield/contact/
Create a custom field for contact

This method lets you create a custom field for contact

**Request Body:**

```json
{
#### GET /customfield/group/contact
Get a list of a custom contact fields set

This method lets you get a list of custom contact and company fields sets

**Response:**
#### POST /customfield/group/contact/
Create a custom fields set for contact

This method lets you create a custom fields set for contact

**Request Body:**

```json
{
#### GET /customfield/project
Get a list of custom project fields

This method lets you get a list of custom project fields

**Parameters:**
#### GET /customfield/project/{id}
Get list of custom fields for project

This method lets you get a list of custom fields for project

**Parameters:**

#### POST /customfield/project/
Create a custom field for project

This method lets you create a custom field for project

**Request Body:**

```json
{
#### GET /customfield/group/project
Get a list of a custom project fields set

This method lets you get a list of custom project fields sets

**Response:**
#### POST /customfield/group/project/
Create a custom fields set for project

This method lets you create a custom fields set for project

**Request Body:**

```json
{
#### GET /customfield/user
Get list of custom employee fields

This method lets you get a list of custom employee fields

**Parameters:**
#### GET /customfield/user/{id}
Get list of custom fields for employee

This method lets you get a list of custom fields for employee

**Parameters:**

#### POST /customfield/user/
Create a custom field for user

This method lets you create a custom field for user

**Request Body:**

```json
{
#### GET /customfield/group/user
Get a list of a custom user fields set

This method lets you get a list of custom user fields sets

**Response:**
#### POST /customfield/group/user/
Create a custom fields set for user

This method lets you create a custom fields set for user

**Request Body:**

```json
{
  "name": "My custom fields set for user"
}
```

#### GET /ping
Checks the availability of the REST service

Checks the availability of the REST service

**Response:**

```json
{
  "result": "success"
}
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

```json
{
  "result": "success",
  "customfields": ""
}
```

```json
{
  "result": "success",
  "customfields": ""
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

{
  "result": "success",
  "customfields": ""
}
```

```json
{
  "result": "success",
  "customfields": ""
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

{
  "result": "success",
  "customfields": ""
}
```

```json
{
  "result": "success",
  "customfields": ""
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

{
  "result": "success",
  "customfields": ""
}
```

```json
{
  "result": "success",
  "customfields": ""
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success"
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "id": 123
}
```

  "result": "success",
  "customfields": ""
}
```

**Response:**

```json
{
  "result": "success",
  "customfields": ""
}
```


```json
{
  "result": "success",
  "customfields": ""
}
```


  "result": "success",
  "statuses": ""
}
```

Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "objects": ""
}
```

  "error": "Rest API error"
}
```

```

{
  "result": "success",
  "requestId": "F558lgNHoNkkkG7BCKaQNk0C49SXHaTc"
}
```

  "rows": " "
}
```


```json
{
  "result": "success",
  "saves": ""
}
```

**Response:**

```json
{
  "result": "success",
  "reports": ""
}
```

{
  "result": "success",
  "report": "@{id=3; name=My report; fields=System.Object[]}"
}
```

}
```

**Response:**

```json
{
  "result": "success",
  "statuses": ""
}
```

```json
{
  "result": "success",
  "processes": ""
}
```

}
```

```

  ],
  "fields": "directory,parentKey,name,key"
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
  "directoryEntries": " "
}
```

}
```

Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 8012,
  "error": "Entry update error"
}
```

}
```


**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "fail",
  "code": 8011,
  "error": "Error add entry"
}
```

**Response:**

```json
{
  "result": "success",
  "directory": " "
}
```

{
  "result": "success",
  "directory": "@{id=5; name=Products; group=; fields=System.Object[]}"
}
```

}
```


```json
{
  "result": "success",
  "posts": ""
}
```

    "date": "01-12-2000",
    "time": "00:00",
    "datetime": "2000-12-01T00:00Z"
  },
  "groups": [
    "@{id=1}"
  ],
  "role": "User",
  "login": "test",
  "password": "testpass",
  "email": "test@test.com",
  "secondaryEmails": [],
  "status": "Active",
  "phones": [
    "@{number=Test phone; maskedNumber=+123456789; type=0}"
  ],
  "position": {
    "id": 23,
    "name": "manager"
  }
}
```

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Response:**

```json
{
  "result": "success",
---

### Projects

---

## HTML Formatting

Planfix API supports HTML markup in `description` fields for tasks and comments.

### Supported HTML Elements

#### Text Formatting:
- `<p>` - paragraphs
- `<br>` - line breaks
- `<strong>` - bold text
- `<em>` - italic text
- `<s>` - strikethrough text
- `<h1>`, `<h2>`, `<h3>` - headings of different levels
- `<span style="...">` - styles (colors, background, alignment)

#### Structural Elements:
- `<ul>`, `<ol>`, `<li>` - lists (bulleted and numbered)
- `<blockquote>` - quotes
- `<table>`, `<tr>`, `<td>` - tables
- `<pre>`, `<code>` - code blocks with syntax highlighting

#### Media and Links:
- `<a href="...">` - links (external, to contacts, to directories)
- `<img src="...">` - images (via `?action=getfile&uniqueid=...`)

#### Styles:
- `style="color:#e74c3c"` - text colors
- `style="background-color:#2980b9"` - background
- `style="text-align: right|center"` - alignment
- `style="margin-left: 40px"` - margins

#### Special Characters:
- Emoji: 😄😘
- HTML entities: `&nbsp;`, `&amp;`, `&lt;`, `&gt;`

### Using HTML

**HTML can be passed directly** to `description` fields for tasks and comments. No special parameters are required.

#### Example for Task:

```json
{
  "name": "Task with HTML formatting",
  "description": "<h2>Header</h2><p><strong>Bold</strong> and <em>italic</em> text</p><ul><li>Item 1</li><li>Item 2</li></ul>"
}
```

#### Example for Comment:

```json
{
  "description": "<p><strong>Important comment</strong></p><p>Text with <span style=\"color:#e74c3c\">red color</span></p>"
}
```

#### Example with Code Block:

```json
{
  "description": "<pre><code class=\"language-python\">def hello():\n    print('Hello')\n</code></pre>"
}
```

### Important Notes

1. **HTML is passed directly** - `isHtml` parameter is not supported and ignored
2. **All HTML elements work** in both task descriptions and comments
3. **API returns HTML** in `description` field when reading tasks and comments
4. **Full support** - all elements from Planfix web interface work through API

### Formatting Utility

To convert plain text to HTML, you can use the `format_text_for_planfix()` function:

```python
from planfix import format_text_for_planfix

# Converts plain text to HTML
html_text = format_text_for_planfix("""
First line
Second line

- Item 1
- Item 2
""")
# Result: <p>First line<br>Second line</p><p><ul><li>Item 1</li><li>Item 2</li></ul></p>
```

For advanced formatting, pass HTML directly.

---

## Custom Field Types

Get custom field types list:
```
GET /customfield/type
```

**Parameters:**
- `access_token` (query) - Authorization token

---

## Complex Filters

Complex filters are used in `/task/list` method when getting task list.

### Filter Parameters

- `type` - numeric filter type identifier
- `operator` - filter operator (`equal`, `notequal`, `gt`, `lt`)
- `value` - filter value (string, number or object)
- `field` - custom field identifier (for filters by custom fields)
- `ubfilter` - nested filter for filtering by analytics record field values

### Request Example

```json
{
  "filters": [
    {
      "type": 1,
      "operator": "equal",
      "value": "value"
    },
    {
      "type": 2,
      "operator": "gt",
      "value": 100
    }
  ]
}
```

---

## File Operations

### File Operations

---

## Data tag Operations

---

## Employee Operations

---

## Directory Operations

---

## Process Operations

---

## Report Operations

---

## Object Operations

---

## Custom field Operations

---

## Monitoring

---

## Silent Mode (No Notifications)

In any data update request, you can add `silent=true` parameter (query parameter).

When used:
- Changes will not be reflected in logs
- Notifications will not be sent

**Usage:**
```
POST /task/{id}?silent=true
```

**Application:**
- Data migration to Planfix from another system
- Periodic data synchronization

---

## Additional Information

### Data Processing

Data received by Planfix can be additionally processed before further use.

### Concurrent Task Changes

When modifying tasks via REST API using `POST /task/{id}` method:
- If task is being modified concurrently, expected change will be queued
- Will execute when task is released
- Response status: `202` (queued) or `200` (completed immediately)

---

## Links

- [Official Planfix REST API Documentation](https://planfix.com/help/REST_API)
- [Authentication](https://planfix.com/help/REST_API_Authorization)
- [Error Codes](https://planfix.com/help/REST_API:_Error_Codes)
- Custom Field Types <!-- TODO: English version not found -->
- [Complex Task Filters](https://planfix.com/help/REST_API:_Complex_task_filters)
- [File Operations](https://planfix.com/help/REST_API:_Working_with_files)

