# Planfix REST API Coverage

> **Status:** This document tracks the implementation status of all Planfix REST API endpoints in this client library.

## 📊 Summary

- **Total API Endpoints:** 106
- **✅ Implemented:** 23
- **🟡 Partial:** 3
- **❌ Not Implemented:** 80

## 📋 Implementation Status

### Tasks

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /task/{id}` | GET | ✅ Implemented | `get_task()` | Full support with fields parameter |
| `POST /task/` | POST | ✅ Implemented | `create_task()` | Full support, HTML formatting |
| `POST /task/{id}` | POST | ✅ Implemented | `update_task()` | Full support, silent mode, fields parameter |
| `POST /task/list` | POST | ✅ Implemented | `get_tasks()` | Full support with pagination and filters |
| `GET /task/{id}/files` | GET | ❌ Not Implemented | - | Get task files |
| `GET /task/templates` | GET | ❌ Not Implemented | - | Get task templates |
| `GET /task/recurring` | GET | ❌ Not Implemented | - | Get recurring tasks |
| `POST /task/filters` | POST | ❌ Not Implemented | - | Get task filters |
| `POST /task/{id}/checklist/list` | POST | ✅ Implemented | `get_task_checklist()` | Get checklist items |
| `POST /task/{id}/comments/list` | POST | ✅ Implemented | `get_task_comments()` | Get task comments |
| `POST /task/{id}/comments/` | POST | ✅ Implemented | `add_task_comment()` | Add comment to task |
| `POST /task/{id}/comments/{commentId}` | POST | ✅ Implemented | `update_task_comment()` | Update task comment |

### Comments

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /comment/{id}` | GET | ✅ Implemented | `get_comment()` | Get comment by ID |
| `DELETE /comment/{id}` | DELETE | ✅ Implemented | `delete_comment()` | Delete comment |
| `POST /contact/{id}/comments/list` | POST | ❌ Not Implemented | - | Get contact comments |
| `POST /contact/{id}/comments/` | POST | ❌ Not Implemented | - | Add comment to contact |
| `POST /contact/{id}/comments/{commentId}` | POST | ❌ Not Implemented | - | Update contact comment |

### Contacts

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /contact/{id}` | GET | ✅ Implemented | `get_contact()` | Full support with fields parameter |
| `POST /contact/{id}` | POST | ❌ Not Implemented | - | Update contact |
| `POST /contact/list` | POST | ✅ Implemented | `get_contacts()` | Full support with pagination and filters |
| `POST /contact/` | POST | ❌ Not Implemented | - | Create contact |
| `POST /contact/import` | POST | ❌ Not Implemented | - | Import contacts |
| `POST /contact/{id}/datatags/` | POST | ❌ Not Implemented | - | Add data tag entry as new comment |
| `POST /contact/{id}/datatags/{commentId}` | POST | ❌ Not Implemented | - | Add data tag entry to existing comment |
| `GET /contact/{id}/files` | GET | ❌ Not Implemented | - | Get contact files |
| `GET /contact/templates` | GET | ❌ Not Implemented | - | Get contact templates |
| `GET /contact/groups` | GET | ❌ Not Implemented | - | Get contact groups |
| `POST /contact/filters` | POST | ❌ Not Implemented | - | Get contact filters |

### Projects

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /project/{id}` | GET | ✅ Implemented | `get_project()` | Full support with fields parameter |
| `POST /project/{id}` | POST | ❌ Not Implemented | - | Update project |
| `POST /project/list` | POST | ✅ Implemented | `get_projects()` | Full support with pagination and filters |
| `POST /project/` | POST | ❌ Not Implemented | - | Create project |
| `GET /project/{id}/files` | GET | ❌ Not Implemented | - | Get project files |
| `GET /project/templates` | GET | ❌ Not Implemented | - | Get project templates |
| `GET /project/groups` | GET | ❌ Not Implemented | - | Get project groups |

### Files

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /file/{id}` | GET | ❌ Not Implemented | - | Get file information |
| `POST /file/{id}` | POST | ❌ Not Implemented | - | Update file |
| `DELETE /file/{id}` | DELETE | ❌ Not Implemented | - | Delete file |
| `GET /file/{id}/download` | GET | ❌ Not Implemented | - | Download file |
| `POST /file/{id}/attach/task` | POST | ❌ Not Implemented | - | Attach file to task |
| `POST /file/{id}/attach/contact` | POST | ❌ Not Implemented | - | Attach file to contact |
| `POST /file/{id}/attach/project` | POST | ❌ Not Implemented | - | Attach file to project |
| `POST /file/` | POST | ❌ Not Implemented | - | Upload file |
| `POST /file/from-url/` | POST | ❌ Not Implemented | - | Upload file from URL |

### Data Tags

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /datatag/{id}` | GET | ✅ Implemented | `get_datatag()` | Full support with fields parameter |
| `POST /datatag/list` | POST | ✅ Implemented | `get_datatags()` | Full support with pagination and filters |
| `GET /datatag/entry/{key}` | GET | ✅ Implemented | `get_datatag_entry()` | Full support with fields parameter |
| `POST /datatag/entry/{key}` | POST | ✅ Implemented | `update_datatag_entry()` | Update data tag entry |
| `DELETE /datatag/entry/{key}` | DELETE | ✅ Implemented | `delete_datatag_entry()` | Delete data tag entry |
| `POST /datatag/{id}/entry/list` | POST | ✅ Implemented | `get_datatag_entries()` | Full support with pagination and filters |
| `POST /task/{id}/datatags/` | POST | ✅ Implemented | `add_task_datatag_entry()` | Add data tag entry as new comment |
| `POST /task/{id}/datatags/{commentId}` | POST | ✅ Implemented | `add_task_datatag_entry_to_comment()` | Add data tag entry to existing comment |

### Users/Employees

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /user/{id}` | GET | ❌ Not Implemented | - | Get user information |
| `POST /user/{id}` | POST | ❌ Not Implemented | - | Update user |
| `POST /user/list` | POST | ❌ Not Implemented | - | Get user list |
| `POST /user/` | POST | ❌ Not Implemented | - | Create user |
| `GET /user/positions` | GET | ❌ Not Implemented | - | Get user positions |
| `GET /user/groups` | GET | ❌ Not Implemented | - | Get user groups |

### Directories

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /directory/{id}` | GET | ❌ Not Implemented | - | Get directory |
| `POST /directory/list` | POST | ❌ Not Implemented | - | Get directory list |
| `POST /directory/{id}/entry/` | POST | ❌ Not Implemented | - | Create directory entry |
| `GET /directory/{id}/entry/{key}` | GET | ❌ Not Implemented | - | Get directory entry |
| `POST /directory/{id}/entry/{key}` | POST | ❌ Not Implemented | - | Update directory entry |
| `DELETE /directory/{id}/entry/{key}` | DELETE | ❌ Not Implemented | - | Delete directory entry |
| `POST /directory/{id}/entry/list` | POST | ❌ Not Implemented | - | Get directory entries |
| `GET /directory/groups` | GET | ❌ Not Implemented | - | Get directory groups |
| `POST /directory/{id}/filters` | POST | ❌ Not Implemented | - | Get directory filters |

### Processes

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /process/task` | GET | ❌ Not Implemented | - | Get task processes |
| `GET /process/task/{id}/statuses` | GET | ❌ Not Implemented | - | Get process statuses |
| `GET /process/contact` | GET | ❌ Not Implemented | - | Get contact processes |

### Reports

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /report/{id}` | GET | ❌ Not Implemented | - | Get report |
| `POST /report/list` | POST | ❌ Not Implemented | - | Get report list |
| `POST /report/{id}/save/list` | POST | ❌ Not Implemented | - | Get report saves |
| `POST /report/{id}/save/{saveId}/data` | POST | ❌ Not Implemented | - | Get report data |
| `POST /report/{id}/generate` | POST | ❌ Not Implemented | - | Generate report |
| `GET /report/status/{requestId}` | GET | ❌ Not Implemented | - | Get report generation status |

### Objects

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /object/{id}` | GET | ❌ Not Implemented | - | Get object |
| `POST /object/list` | POST | ❌ Not Implemented | - | Get object list |
| `GET /object/{id}/statuses` | GET | ❌ Not Implemented | - | Get object statuses |

### Custom Fields

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /customfield/type` | GET | ❌ Not Implemented | - | Get custom field types |
| `GET /customfield/datatag/{id}` | GET | ❌ Not Implemented | - | Get data tag custom field |
| `GET /customfield/directory/{id}` | GET | ❌ Not Implemented | - | Get directory custom field |
| `GET /customfield/main` | GET | ❌ Not Implemented | - | Get main custom fields |
| `POST /customfield/main/` | POST | ❌ Not Implemented | - | Create main custom field |
| `POST /customfield/main/{id}` | POST | ❌ Not Implemented | - | Update main custom field |
| `GET /customfield/task` | GET | ❌ Not Implemented | - | Get task custom fields |
| `GET /customfield/task/{id}` | GET | ❌ Not Implemented | - | Get task custom field |
| `POST /customfield/task/` | POST | ❌ Not Implemented | - | Create task custom field |
| `GET /customfield/group/task` | GET | ❌ Not Implemented | - | Get task custom field groups |
| `POST /customfield/group/task/` | POST | ❌ Not Implemented | - | Create task custom field group |
| `GET /customfield/contact` | GET | ❌ Not Implemented | - | Get contact custom fields |
| `GET /customfield/contact/{id}` | GET | ❌ Not Implemented | - | Get contact custom field |
| `POST /customfield/contact/` | POST | ❌ Not Implemented | - | Create contact custom field |
| `GET /customfield/group/contact` | GET | ❌ Not Implemented | - | Get contact custom field groups |
| `POST /customfield/group/contact/` | POST | ❌ Not Implemented | - | Create contact custom field group |
| `GET /customfield/project` | GET | ❌ Not Implemented | - | Get project custom fields |
| `GET /customfield/project/{id}` | GET | ❌ Not Implemented | - | Get project custom field |
| `POST /customfield/project/` | POST | ❌ Not Implemented | - | Create project custom field |
| `GET /customfield/group/project` | GET | ❌ Not Implemented | - | Get project custom field groups |
| `POST /customfield/group/project/` | POST | ❌ Not Implemented | - | Create project custom field group |
| `GET /customfield/user` | GET | ❌ Not Implemented | - | Get user custom fields |
| `GET /customfield/user/{id}` | GET | ❌ Not Implemented | - | Get user custom field |
| `POST /customfield/user/` | POST | ❌ Not Implemented | - | Create user custom field |
| `GET /customfield/group/user` | GET | ❌ Not Implemented | - | Get user custom field groups |
| `POST /customfield/group/user/` | POST | ❌ Not Implemented | - | Create user custom field group |

### Monitoring

| Endpoint | Method | Status | Client Method | Notes |
|----------|--------|--------|---------------|-------|
| `GET /ping` | GET | ✅ Implemented | `ping()` | API health check |

## 🔍 Search Functionality

The client provides search functionality through existing methods:

- **Task Search:** Uses `get_tasks()` with filters parameter
- **Contact Search:** Uses `get_contacts()` with filters parameter
- **Project Search:** Uses `get_projects()` with filters parameter

These are implemented as CLI utilities (`search.py`) that wrap the existing client methods.

## 📝 Notes

### Partial Implementations

1. **Task Comments:** Full CRUD support, but contact comments are not implemented
2. **Task Checklist:** Read-only support, advanced operations not implemented
3. **Projects/Contacts:** Read-only support, create/update operations not implemented

### Implementation Priorities

Based on common use cases, suggested implementation priorities:

1. **High Priority:**
   - File operations (upload, download, attach)
   - Project create/update
   - Contact create/update

2. **Medium Priority:**
   - Data tags operations
   - Task templates
   - Recurring tasks

3. **Low Priority:**
   - Custom fields management
   - Reports
   - Processes
   - Directories
   - Users/Employees

## 🔗 Related Documentation

- [Full API Reference](api-reference.md) - Complete API documentation
- [Architecture](../architecture.md) - Client architecture and design patterns
- [AI Agent Usage](ai-agent-usage.md) - Usage examples for automation

