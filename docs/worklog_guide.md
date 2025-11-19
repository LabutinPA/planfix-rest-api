# Worklog Guide (Actual Work Time)

> **Goal:** Practical guide for developers on adding actual work time entries to Planfix

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Core Concepts](#core-concepts)
3. [Worklog Data Tag Structure](#worklog-data-tag-structure)
4. [Creating Worklog Entry](#creating-worklog-entry)
5. [Multiple Entries in One Comment](#multiple-entries-in-one-comment)
6. [Helper Methods](#helper-methods)
7. [Usage Examples](#usage-examples)
8. [Common Problems and Solutions](#common-problems-and-solutions)

---

## Quick Start

### ⚠️ Important: Getting Field IDs

**Worklog data tag field IDs may differ between accounts!** Before using examples, you need to get actual field IDs:

```python
# 1. Find worklog data tag
worklog_datatag_id = client.find_worklog_datatag()
if not worklog_datatag_id:
    raise ValueError("Worklog data tag not found")

# 2. Get structure and find field IDs
datatag = client.get_datatag(worklog_datatag_id, fields="id,name,fields")

field_ids = {}
for field in datatag.fields or []:
    field_name = field.get("name", "").lower()
    field_id = field.get("id")
    field_type = field.get("type")

    if "date" in field_name or "дата" in field_name:
        field_ids["date"] = field_id
    elif ("time" in field_name or "period" in field_name or
          "время" in field_name or "период" in field_name):
        if field_type == 6:  # Period of time
            field_ids["time"] = field_id
    elif "work" in field_name or "вид" in field_name:
        if field_type == 9:  # Directory entry
            field_ids["work_type"] = field_id
    elif "employee" in field_name or "сотрудник" in field_name:
        if field_type == 14:  # Users array
            field_ids["employee"] = field_id

# Now use field_ids["date"], field_ids["time"], etc.
```

### Minimal Example

```python
from planfix import PlanfixClient, load_config

config = load_config('config.json')
client = PlanfixClient(config)

# Find worklog data tag (ID may differ between accounts!)
worklog_datatag_id = client.find_worklog_datatag()
if not worklog_datatag_id:
    raise ValueError("Worklog data tag not found")

# Get work types from existing worklog entries (recommended)
work_types = client.get_work_types_from_worklog()
# work_types = {20: "Development", 1: "Design", 37: "Research", ...}

# Get structure to determine field IDs
datatag = client.get_datatag(worklog_datatag_id, fields="id,name,fields")

# Find field IDs (date and time period)
date_field_id = None
time_field_id = None
for field in datatag.fields or []:
    field_name = field.get("name", "").lower()
    if "date" in field_name or "дата" in field_name:
        date_field_id = field.get("id")
    elif ("time" in field_name or "period" in field_name or
          "время" in field_name or "период" in field_name):
        if field.get("type") == 6:  # Period of time
            time_field_id = field.get("id")

# Create work entry (2 hours)
items = [{
    "customFieldData": [
        {
            "field": {"id": date_field_id},
            "value": {"date": "27-01-2025"}
        },
        {
            "field": {"id": time_field_id},
            "value": {
                "from": {"time": "10:00"},
                "to": {"time": "12:00"}
            }
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True  # Without notifications
)

# ⚠️ IMPORTANT: Field 'description' CANNOT be passed in data tag entry creation request!
# To add text to comment, use one of two methods:

# Method 1: Update comment after creation
client.update_task_comment(1470, comment.id, "Work completed: 2h 0m")

# Method 2: Create comment with text first, then add worklog
# (see section "Adding worklog to existing comment")

print(f"Worklog entry created in comment {comment.id}")
```

---

## Core Concepts

### What is Worklog?

**Worklog (Actual work time)** is a way to record actual time worked on a task in Planfix.

### How It Works in Planfix?

1. **Data Tag** - special data type for structured information
2. **Worklog Data Tag** - data tag for recording actual work time (usually called "Actual work time")
3. **Data Tag Entry** - one work record (date, time, work type, employee)
4. **Comment** - task comment to which data tag entry is attached

### ⚠️ Important: Worklog Data Tag ID May Differ

**Worklog data tag ID is NOT fixed** and may differ between Planfix accounts!

- In some accounts it may be ID 3
- In other accounts it may be a different ID
- **Recommendation:** Always search for worklog data tag by name, don't use fixed ID

### ⚠️ CRITICALLY IMPORTANT: Field `description` Cannot Be Passed

**Field `description` CANNOT be passed in data tag entry creation request!** This causes JSON parsing error (code: 30).

**Two ways to add text to comment with worklog:**

1. **Create worklog entry, then update text:**
   ```python
   comment = client.add_task_datatag_entry(task_id, datatag_id, items)
   client.update_task_comment(task_id, comment.id, "Comment text")
   ```

2. **Create comment with text first, then add worklog:**
   ```python
   comment = client.add_task_comment(task_id, "Comment text")
   client.add_task_datatag_entry_to_comment(task_id, comment.id, datatag_id, items)
   ```

### ⚠️ Important: Employee Field Not Needed

**Employee field does NOT need to be specified** - worklog is created automatically on behalf of logged-in user.

### How to Find Worklog Data Tag?

```python
def find_worklog_datatag(client: PlanfixClient) -> int | None:
    """Find worklog data tag by name."""
    # Get all data tags
    datatags = client.get_datatags(page_size=100, fields="id,name")

    # Search by keywords in name
    for dt in datatags:
        if dt.name:
            name_lower = dt.name.lower()
            # Search by keywords
            if any(keyword in name_lower for keyword in [
                "actual", "worklog", "work log", "фактическое",
                "work time", "time tracking", "время работы"
            ]):
                return dt.id

    return None  # Not found
```

### Data Structure

```
Task
  └── Comment
      └── Data Tag Entry (Work record)
          ├── Date (field ID 3)
          ├── Time Period (field ID 4)
          ├── Work Type (field ID 5, optional)
          └── Employees (field ID 16, optional)
```

---

## Worklog Data Tag Structure

### Worklog Data Tag Fields

**Note:** Field IDs may differ between accounts. Use `get_datatag()` method to get actual field IDs.

Typical worklog data tag structure:

| Field | ID | Type | Required | Description |
|-------|-----|------|----------|-------------|
| Date | 3 | Date (3) | ✅ Yes | Work date (format: "DD-MM-YYYY") |
| Time Period | 4 | Period of Time (6) | ✅ Yes | Work start and end time |
| Work Type | 5 | Directory Entry (9) | ❌ No | Work type from directory (e.g., "Development", "Testing") |
| Employees | 16 | Users Array (14) | ❌ No | List of employees who performed work |

### Getting Data Tag Structure

```python
# First find worklog data tag
worklog_datatag_id = find_worklog_datatag(client)
if not worklog_datatag_id:
    raise ValueError("Worklog data tag not found")

# Get worklog data tag structure
datatag = client.get_datatag(worklog_datatag_id, fields="id,name,group,fields")

print(f"Data tag: {datatag.name}")
print(f"Fields:")

field_ids = {}
for field in datatag.fields or []:
    field_id = field.get("id")
    field_name = field.get("name", "Unknown")
    field_type = field.get("type")
    field_ids[field_name] = field_id
    print(f"  - {field_name}: ID {field_id}, Type {field_type}")
```

---

## Creating Worklog Entry

### Basic Example (date + time)

```python
# Get field IDs (see section "Important: Getting Field IDs" above)
# Assume field_ids are already obtained

items = [{
    "customFieldData": [
        {
            "field": {"id": field_ids["date"]},
            "value": {"date": "27-01-2025"}
        },
        {
            "field": {"id": field_ids["time"]},
            "value": {
                "from": {"time": "10:00"},
                "to": {"time": "12:00"}
            }
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True
)

# Add text to comment (if needed)
if comment.id:
    client.update_task_comment(1470, comment.id, "Work completed: 2h 0m")
```

### With Work Type

```python
# Method 1: Get work types from existing worklog entries (recommended)
# This method extracts work types from real worklog entries where names are already filled
work_types = client.get_work_types_from_worklog()
# work_types = {20: "Development", 1: "Design", 37: "Research", ...}

# Find needed work type
work_type_key = None
for key, name in work_types.items():
    if name == "Development":
        work_type_key = key
        break

# Method 2: Get work types from directory (may not have names in list)
# Directory ID 10 - work types directory
entries = client.get_directory_entries(10, fields="id,name,key")

work_type_entry = None
for entry in entries:
    if entry.name == "Development":
        work_type_entry = entry
        break

# Create worklog entry with work type
items = [{
    "customFieldData": [
        {
            "field": {"id": field_ids["date"]},
            "value": {"date": "27-01-2025"}
        },
        {
            "field": {"id": field_ids["time"]},
            "value": {
                "from": {"time": "10:00"},
                "to": {"time": "12:00"}
            }
        },
        {
            "field": {"id": field_ids["work_type"]},  # Work type
            "value": {"id": work_type_entry.key}  # Use key, not id!
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True
)

# Add text to comment (if needed)
if comment.id:
    client.update_task_comment(1470, comment.id, "Development: 2h 0m")
```

### With Employee

```python
items = [{
    "customFieldData": [
        {
            "field": {"id": field_ids["date"]},
            "value": {"date": "27-01-2025"}
        },
        {
            "field": {"id": field_ids["time"]},
            "value": {
                "from": {"time": "10:00"},
                "to": {"time": "12:00"}
            }
        },
        {
            "field": {"id": field_ids["employee"]},  # Employees (type 14 - array!)
            "value": [
                {"id": "user:1"}  # User ID
            ]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True
)

# Add text to comment (if needed)
if comment.id:
    client.update_task_comment(1470, comment.id, "Work completed: 2h 0m")
```

---

## Multiple Entries in One Comment

### Can I Add Multiple Worklog Entries to One Comment?

**Yes!** API supports multiple items in one comment. Each item is a separate work record.

### Example: Two Work Periods in One Day

```python
# Two work periods in one day
# Assume field_ids and worklog_datatag_id are already obtained (see section "Important: Getting Field IDs")

items = [
    {
        "customFieldData": [
            {
                "field": {"id": field_ids["date"]},
                "value": {"date": "27-01-2025"}
            },
            {
                "field": {"id": field_ids["time"]},
                "value": {
                    "from": {"time": "10:00"},
                    "to": {"time": "12:00"}
                }
            }
        ]
    },
    {
        "customFieldData": [
            {
                "field": {"id": field_ids["date"]},
                "value": {"date": "27-01-2025"}
            },
            {
                "field": {"id": field_ids["time"]},
                "value": {
                    "from": {"time": "14:00"},
                    "to": {"time": "16:00"}
                }
            }
        ]
    }
]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,  # Two items = two entries
    silent=True
)

# Add text to comment (if needed)
if comment.id:
    client.update_task_comment(1470, comment.id, "Work completed: 4h 0m (two periods)")
```

### Example: Work on Different Days

```python
# Assume field_ids and worklog_datatag_id are already obtained
items = [
    {
        "customFieldData": [
            {
                "field": {"id": field_ids["date"]},
                "value": {"date": "27-01-2025"}
            },
            {
                "field": {"id": field_ids["time"]},
                "value": {
                    "from": {"time": "10:00"},
                    "to": {"time": "12:00"}
                }
            }
        ]
    },
    {
        "customFieldData": [
            {
                "field": {"id": field_ids["date"]},
                "value": {"date": "28-01-2025"}
            },
            {
                "field": {"id": field_ids["time"]},
                "value": {
                    "from": {"time": "14:00"},
                    "to": {"time": "18:00"}
                }
            }
        ]
    }
]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True
)

# Add text to comment (if needed)
if comment.id:
    client.update_task_comment(1470, comment.id, "Work completed: 6h 0m (Jan 27-28)")
```

---

## Helper Methods

### Getting Work Types

#### Method 1: From Existing Worklog Entries (Recommended)

```python
# Get work types from real worklog entries
# This method extracts unique work types from existing entries,
# where names are already filled by API
work_types = client.get_work_types_from_worklog()
# Result: {20: "Development", 1: "Design", 37: "Research", ...}

# Usage
for key, name in work_types.items():
    print(f"{key}: {name}")

# Find needed work type
work_type_key = next(
    (key for key, name in work_types.items() if name == "Development"),
    None
)
```

**Advantages:**
- ✅ Names are already filled by API from directory entries
- ✅ Shows only actually used work types
- ✅ Doesn't require knowing directory ID

#### Method 2: From Directory Directly

```python
# Get all entries from directory "Work Types" (ID 10)
entries = client.get_directory_entries(
    directory_id=10,
    fields="id,name,key"
)

# Find needed entry
work_type_entry = None
for entry in entries:
    if entry.name == "Development":
        work_type_entry = entry
        break

if work_type_entry:
    work_type_key = work_type_entry.key
```

**Note:** Some entries may not have `name` in list, but have it when retrieved separately via `get_directory_entry()`.

### Getting Worklog Data Tag Field IDs

```python
def find_worklog_datatag(client: PlanfixClient) -> int | None:
    """Find worklog data tag by name."""
    # Get all data tags
    datatags = client.get_datatags(page_size=100, fields="id,name")

    # Search by keywords in name
    for dt in datatags:
        if dt.name:
            name_lower = dt.name.lower()
            # Search by keywords
            if any(keyword in name_lower for keyword in [
                "actual", "worklog", "work log", "фактическое",
                "work time", "time tracking", "время работы"
            ]):
                return dt.id

    return None  # Not found


def get_worklog_field_ids(client: PlanfixClient, datatag_id: int | None = None) -> dict:
    """Get worklog data tag field IDs."""
    # If ID not specified, find by name
    if datatag_id is None:
        datatag_id = find_worklog_datatag(client)
        if not datatag_id:
            raise ValueError("Worklog data tag not found")

    datatag = client.get_datatag(datatag_id, fields="id,name,fields")

    field_ids = {}
    for field in datatag.fields or []:
        field_name = field.get("name", "").lower()
        field_id = field.get("id")

        if "date" in field_name or "дата" in field_name:
            field_ids["date"] = field_id
        elif ("time" in field_name or "period" in field_name or
              "время" in field_name or "период" in field_name):
            if field.get("type") == 6:  # Period of time
                field_ids["time"] = field_id
        elif "work" in field_name or "вид" in field_name:
            if field.get("type") == 9:  # Directory entry
                field_ids["work_type"] = field_id
        elif "employee" in field_name or "сотрудник" in field_name:
            if field.get("type") == 14:  # Users array
                field_ids["employee"] = field_id

    return field_ids
```

### Creating Worklog Entry (Simplified Method)

```python
def create_worklog_entry(
    client: PlanfixClient,
    task_id: int,
    date: str,  # "DD-MM-YYYY"
    start_time: str,  # "HH:MM"
    end_time: str,  # "HH:MM"
    work_type_key: int | None = None,  # Directory entry key
    employee_id: str | None = None,  # "user:123"
    comment_text: str | None = None,
    silent: bool = True,
    datatag_id: int | None = None  # If not specified, will be found automatically
) -> Comment:
    """Create worklog entry with simplified interface."""

    # Find worklog data tag if not specified
    if datatag_id is None:
        datatag_id = find_worklog_datatag(client)
        if not datatag_id:
            raise ValueError("Worklog data tag not found")

    # Get field IDs
    field_ids = get_worklog_field_ids(client, datatag_id)

    # Create customFieldData
    custom_field_data = [
        {
            "field": {"id": field_ids["date"]},
            "value": {"date": date}
        },
        {
            "field": {"id": field_ids["time"]},
            "value": {
                "from": {"time": start_time},
                "to": {"time": end_time}
            }
        }
    ]

    # Add work type (if specified)
    if work_type_key and "work_type" in field_ids:
        custom_field_data.append({
            "field": {"id": field_ids["work_type"]},
            "value": {"id": work_type_key}
        })

    # Note: Employee is determined automatically from logged-in user.
    # Add employee only if explicitly specified (rarely needed).
    if employee_id and "employee" in field_ids:
        custom_field_data.append({
            "field": {"id": field_ids["employee"]},
            "value": [{"id": employee_id}]
        })

    # Create items
    items = [{"customFieldData": custom_field_data}]

    # Add worklog entry (without description - API doesn't support it)
    comment = client.add_task_datatag_entry(
        task_id=task_id,
        datatag_id=datatag_id,
        items=items,
        silent=silent
    )

    # Add text to comment if specified (update after creation)
    if comment_text and comment.id:
        client.update_task_comment(task_id, comment.id, comment_text)

    return comment
```

### Using Helper Method

```python
# Simple worklog entry creation
comment = create_worklog_entry(
    client=client,
    task_id=1470,
    date="27-01-2025",
    start_time="10:00",
    end_time="12:00",
    comment_text="Work completed: 2h 0m"
)

# With work type (employee not needed - determined automatically)
# Get work types (recommended to use get_work_types_from_worklog)
work_types = client.get_work_types_from_worklog()
work_type_key = next(
    (key for key, name in work_types.items() if name == "Development"),
    None
)

comment = create_worklog_entry(
    client=client,
    task_id=1470,
    date="27-01-2025",
    start_time="10:00",
    end_time="12:00",
    work_type_key=work_type_key,  # Key from worklog entries or directory
    comment_text="Development: 2h 0m"
)
```

---

## Usage Examples

### Example 1: Creating Task and Adding Worklog

```python
from planfix import PlanfixClient, load_config
from datetime import datetime

config = load_config('config.json')
client = PlanfixClient(config)

# 1. Create task
task = client.create_task({
    "name": "Implement feature X",
    "description": "Task description",
    "project": {"id": 1470},
    "owner": {"id": "user:1"}  # On behalf of user
})

print(f"Task created: {task.id}")

# 2. Add worklog entry
today = datetime.now().strftime("%d-%m-%Y")
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},
            "value": {"date": today}
        },
        {
            "field": {"id": 4},
            "value": {
                "from": {"time": "10:00"},
                "to": {"time": "12:00"}
            }
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=task.id,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(task.id, comment.id, "Work completed: 2h 0m")

print(f"Worklog entry added to comment {comment.id}")
```

### Example 2: Multiple Work Periods

```python
# Find worklog data tag and get field IDs (see section "Important: Getting Field IDs")
worklog_datatag_id = client.find_worklog_datatag()
if not worklog_datatag_id:
    raise ValueError("Worklog data tag not found")

datatag = client.get_datatag(worklog_datatag_id, fields="id,name,fields")
field_ids = {}
for field in datatag.fields or []:
    field_name = field.get("name", "").lower()
    if "date" in field_name or "дата" in field_name:
        field_ids["date"] = field.get("id")
    elif ("time" in field_name or "period" in field_name or
          "время" in field_name or "период" in field_name):
        if field.get("type") == 6:
            field_ids["time"] = field.get("id")

# Work in two periods in one day
items = [
    {
        "customFieldData": [
            {"field": {"id": field_ids["date"]}, "value": {"date": "27-01-2025"}},
            {"field": {"id": field_ids["time"]}, "value": {"from": {"time": "10:00"}, "to": {"time": "12:00"}}}
        ]
    },
    {
        "customFieldData": [
            {"field": {"id": field_ids["date"]}, "value": {"date": "27-01-2025"}},
            {"field": {"id": field_ids["time"]}, "value": {"from": {"time": "14:00"}, "to": {"time": "16:00"}}}
        ]
    }
]

comment = client.add_task_datatag_entry(
    task_id=1470,
    datatag_id=worklog_datatag_id,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(1470, comment.id, "Work completed: 4h 0m (two periods)")
```

---

## Common Problems and Solutions

### Problem: Cannot Get Work Type Names from Directory

**Symptoms:**
- `get_directory_entries()` returns entries without `name`
- `get_directory_entry()` returns entry without `name` or gives error "Entry not found"

**Cause:**
- Some entries may be archived or deleted
- API may not return `name` in entries list for some records

**Solution:**
Use `get_work_types_from_worklog()` method - it extracts work types from real worklog entries where names are already filled by API:

```python
# Recommended way
work_types = client.get_work_types_from_worklog()
# work_types = {20: "Development", 1: "Design", 37: "Research", ...}

# Find needed work type
work_type_key = next(
    (key for key, name in work_types.items() if name == "Development"),
    None
)
```

**Advantages:**
- ✅ Names are already filled by API from directory entries
- ✅ Shows only actually used work types
- ✅ Doesn't require knowing directory ID
- ✅ Works even if some entries are archived

### Problem 1: customFieldData Empty When Getting Entry

**Cause:** Field IDs not specified in `fields` parameter.

**Solution:**
```python
# ❌ Incorrect
entry = client.get_datatag_entry(entry_key=1, fields="id,key,customFieldData")

# ✅ Correct
entry = client.get_datatag_entry(
    entry_key=1,
    # Include field IDs! Use actual IDs from field_ids
    fields=f"id,key,customFieldData,{field_ids['date']},{field_ids['time']},{field_ids.get('work_type', '')},{field_ids.get('employee', '')}"
)
```

### Problem 2: Incorrect Format for Directory Entry

**Cause:** Using `id` instead of `key` for directory entry.

**Solution:**
```python
# ❌ Incorrect
{"field": {"id": 5}, "value": {"id": entry.id}}

# ✅ Correct
{"field": {"id": 5}, "value": {"id": entry.key}}  # Use key!
```

### Problem 3: Incorrect Format for Users Array

**Cause:** Incorrect format for field type 14 (Users Array).

**Solution:**
```python
# ❌ Incorrect
{"field": {"id": 16}, "value": {"id": "user:1"}}

# ✅ Correct
{"field": {"id": 16}, "value": [{"id": "user:1"}]}  # Array of objects!
```

### Problem 4: Don't Know Field IDs

**Solution:** Get data tag structure:
```python
datatag = client.get_datatag(3, fields="id,name,fields")
for field in datatag.fields or []:
    print(f"{field['name']}: ID {field['id']}, Type {field['type']}")
```

---

## Additional Resources

- [usage_examples.md](usage_examples.md) - practical examples
- [developer-guide.md](developer-guide.md) - developer guide
- [ai-agent-usage.md](ai-agent-usage.md) - examples for AI agents
- [api-reference.md](api-reference.md) - API reference

---

