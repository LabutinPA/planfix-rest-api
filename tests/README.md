# Tests for Planfix REST API Client

## 📋 Description

Integration tests for working with real Planfix REST API.

## 🚀 Quick Start

### Running with pytest (recommended)

```bash
# All integration tests
pytest tests/test_integration.py -v -m integration

# Specific test
pytest tests/test_integration.py::test_get_task -v -m integration

# With all output
pytest tests/test_integration.py -v -m integration -s
```

### Running with Python (basic tests)

```bash
python tests/test_integration.py
```

## ⚙️ Configuration

### Test Project (Sandbox)

All integration tests use a dedicated test project in Planfix:

- **Project ID:** `1470`
- **Project Name:** `MCP Server Tests`
- **Description:** Sandbox for testing all Planfix API functionality

**Default Behavior:**
- Tests automatically use project `1470` if `PLANFIX_TEST_PROJECT_ID` is not set
- Tests can automatically create test tasks, comments, and other data in this project
- This project is safe to use for testing - it's designed for this purpose

### Setting Up Test Data

**Option 1: Automatic Setup (Recommended)**

Run the setup script to create test data:

```bash
python tests/setup_test_data.py
```

This will create test tasks and comments in project 1470.

**Option 2: Manual Setup**

Create test tasks manually in project 1470, then set environment variables:

**Windows PowerShell:**
```powershell
$env:PLANFIX_TEST_TASK_ID = "12345"
$env:PLANFIX_TEST_PROJECT_ID = "1470"  # Optional, 1470 is default
$env:PLANFIX_TEST_CONTACT_ID = "11111"
```

**Windows CMD:**
```cmd
set PLANFIX_TEST_TASK_ID=12345
set PLANFIX_TEST_PROJECT_ID=1470
set PLANFIX_TEST_CONTACT_ID=11111
```

**Linux/Mac:**
```bash
export PLANFIX_TEST_TASK_ID=12345
export PLANFIX_TEST_PROJECT_ID=1470
export PLANFIX_TEST_CONTACT_ID=11111
```

### Configuration

Ensure `config.json` is configured with a valid API token.

## 📝 Tests

### Basic Tests (work without environment variables)

- `test_config_load` - configuration loading
- `test_client_init` - client initialization
- `test_ping` - API availability check (ping endpoint)
- `test_get_tasks_list` - getting task list
- `test_get_contacts_list` - getting contact list
- `test_get_projects_list` - getting project list

### Task Tests (require PLANFIX_TEST_TASK_ID)

- `test_get_task` - get task by ID
- `test_create_task` - create task
- `test_update_task_silent` - update task with silent=true

### Comment Tests (require PLANFIX_TEST_TASK_ID)

- `test_get_task_comments` - get comment list
- `test_add_task_comment` - add comment
- `test_add_task_comment_html` - add HTML comment

### Data Tags Tests

- `test_get_datatag` - get data tag by ID
- `test_get_datatags_list` - get data tags list
- `test_get_datatag_entry` - get data tag entry by key
- `test_get_datatag_entries` - get data tag entries list

### Checklist Tests (require PLANFIX_TEST_TASK_ID)

- `test_get_task_checklist` - get task checklist items

### Contact Tests (require PLANFIX_TEST_CONTACT_ID)

- `test_get_contact` - get contact by ID

### Project Tests (require PLANFIX_TEST_PROJECT_ID)

- `test_get_project` - get project by ID

### Search Tests

- `test_search_tasks` - search tasks
- `test_search_contacts` - search contacts
- `test_search_projects` - search projects

### Error Handling Tests

- `test_get_nonexistent_task` - get non-existent task
- `test_get_nonexistent_comment` - get non-existent comment

### Unicode Support Tests

- `test_task_name_unicode` - Unicode in task name (Japanese, Chinese, and other scripts, emoji, etc.)
- `test_task_description_unicode` - Unicode in task description
- `test_comment_text_unicode` - Unicode in comment text
- `test_comment_html_unicode` - Unicode in HTML comments
- `test_contact_name_unicode` - Unicode in contact names (read-only, creation not implemented)
- `test_update_task_unicode` - Unicode when updating tasks
- `test_update_comment_unicode` - Unicode when updating comments
- `test_checklist_item_unicode` - Unicode in checklist items (read-only)

**Note:** Unicode tests verify support for various scripts (Japanese, Chinese, Korean, Arabic, and others), emoji, and special characters in all text fields.

### Cache Tests (`tests/test_cache.py`)

- `TestCacheEntry` - cache entry creation and expiration
- `TestReferenceCache` - cache operations (get, set, clear, get_or_fetch)
- `TestDirectoriesAPICache` - directory caching
- `TestWorklogAPICache` - worklog caching (work types, field IDs, data tag ID)

**Note:** Cache tests verify that reference data (directories, work types) is cached correctly and cache expiration works as expected.

## 🔍 pytest Markers

All integration tests are marked with `@pytest.mark.integration`.

To run only integration tests:
```bash
pytest -m integration
```

## ⚠️ Important Notes

1. **Tests create real data** in Planfix (tasks, comments)
2. **Tests may modify existing data** (if using real IDs)
3. **Use a test account** or be careful with production data
4. **Some tests require environment variables** - they will be skipped if variables are not set

## 📊 Example Output

```
tests/test_integration.py::test_config_load PASSED
tests/test_integration.py::test_client_init PASSED
tests/test_integration.py::test_get_tasks_list PASSED
tests/test_integration.py::test_get_task PASSED
tests/test_integration.py::test_create_task PASSED
...

========== 15 passed, 3 skipped in 5.23s ==========
```
