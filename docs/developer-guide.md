# PlanFix API Developer Guide

> **Understanding PlanFix structure and concepts**

## Table of Contents

1. [Introduction](#introduction)
2. [Core Concepts](#core-concepts)
3. [Understanding PlanFix Architecture](#understanding-planfix-architecture)
4. [Working with Data Tags](#working-with-data-tags)
5. [Working with Directories](#working-with-directories)
6. [Common Patterns](#common-patterns)
7. [Troubleshooting](#troubleshooting)
8. [Examples](#examples)

---

## Introduction

PlanFix is a **platform/framework** for building custom CRM systems, not a ready-made CRM. Many features (including time tracking) are implemented as configurable features through the "Analytics" (Data Tags) system.

### Why This Guide?

If you're new to PlanFix API, you might find it confusing because:
- PlanFix uses custom terminology (Data Tags, Directories, Analytics)
- Many features are configurable, not hardcoded
- API requires explicit field IDs to get data
- Relationships between objects are not immediately obvious

This guide will help you understand PlanFix structure and avoid common pitfalls.

---

## Core Concepts

### 1. Data Tag (Analytics)

**What it is:** A structured data template that can be attached to task comments.

**In PlanFix UI:** Called "Analytics"

**Think of it as:** A form template with predefined fields.

**Example:** Time tracking (worklog) is a Data Tag with fields: Date, Time Period, Work Type, Employees.

```python
# Data Tag structure
{
  "id": 3,
  "name": "Actual work time",
  "fields": [
    {"id": 3, "name": "Дата", "type": 3},      # Date
    {"id": 4, "name": "Период времени", "type": 6},  # Time period
    {"id": 5, "name": "Вид работы", "type": 9},  # Work type (Directory entry)
    {"id": 16, "name": "Сотрудники", "type": 14}  # Employees
  ]
}
```

### 2. Data Tag Entry

**What it is:** A specific record/instance of a Data Tag with actual values.

**Think of it as:** A filled form with actual data.

**Example:** A worklog entry for 2 hours of "Development" work on Nov 17.

```python
# Data Tag Entry structure
{
  "key": 1,  # Unique identifier (NOT id!)
  "task": {"id": 13},
  "comment": {"id": 95232274},
  "customFieldData": [
    {"field": {"id": 3}, "value": {"date": "17-11-2025"}},
    {"field": {"id": 4}, "value": {"from": {"time": "19:25"}, "to": {"time": "22:00"}}},
    {"field": {"id": 5}, "value": {"id": 20}},  # Directory entry reference
    {"field": {"id": 16}, "value": [{"id": "user:1"}]}
  ]
}
```

### 3. Directory (Reference Book)

**What it is:** A hierarchical reference book with groups and entries.

**Think of it as:** A dropdown list or category tree.

**Example:** "Work Types" directory with groups (Design, Programming) and entries (Development, Debugging).

```python
# Directory structure
{
  "id": 10,
  "name": "Виды работ",  # "Work Types"
  "entries": [
    {"key": 15, "name": "Программирование", "isGroup": true, "parentKey": 0},
    {"key": 20, "name": "Разработка", "isGroup": false, "parentKey": 15}
  ]
}
```

### 4. Directory Entry

**What it is:** A specific item in a Directory.

**Think of it as:** An option in a dropdown list.

**Example:** "Development" is a Directory Entry in "Work Types" directory.

```python
# Directory Entry structure
{
  "key": 20,  # Unique identifier (NOT id!)
  "name": "Разработка",  # "Development"
  "parentKey": 15,  # Parent group
  "isGroup": false,
  "customFieldData": [
    {"field": {"id": 53}, "value": "Разработка"},  # Name
    {"field": {"id": 54}, "value": "1"}  # Rate
  ]
}
```

### 5. Custom Fields

**What it is:** Additional fields that can be added to various objects.

**Where used:** Tasks, Contacts, Projects, Directories, Data Tags, Users.

**Example:** Directory Entry "Development" has custom field "Rate" (Ставка) = 1.0.

---

## Understanding PlanFix Architecture

### The Big Picture

```
Task
  └── Comment
        └── Data Tag Entry (Analytics)
              ├── Field: Date
              ├── Field: Time Period
              ├── Field: Work Type → Directory Entry
              │                      └── Custom Field: Rate
              └── Field: Employees
```

### Key Relationships

1. **Task → Comment → Data Tag Entry**
   - Task can have multiple comments
   - Comment can have multiple Data Tag Entries
   - Data Tag Entry belongs to one Comment

2. **Data Tag Entry → Directory Entry**
   - Data Tag field (type 9) references Directory Entry
   - Directory Entry can have custom fields
   - Custom fields from Directory Entry are displayed in Data Tag Entry

3. **Directory → Directory Entry**
   - Directory contains multiple entries
   - Entries can be grouped (hierarchical)
   - Entries can have custom fields

### Important: Key vs ID

⚠️ **CRITICAL:** PlanFix uses `key` for Directory Entries and Data Tag Entries, NOT `id`!

- ✅ Use `key` to identify entries
- ❌ Don't use `id` (it may not exist or be different)

---

## Working with Data Tags

### Getting Data Tag Structure

```python
from planfix import PlanfixClient, load_config

client = PlanfixClient(load_config())

# Get all data tags
datatags = client.get_datatags(fields="id,name,group,fields")

# Get specific data tag (worklog)
worklog_dt = client.get_datatag(3, fields="id,name,group,fields")

# Access fields
for field in worklog_dt.fields:
    print(f"Field {field['id']}: {field['name']} (type {field['type']})")
```

### Getting Data Tag Entries

⚠️ **IMPORTANT:** To get `customFieldData`, you MUST specify field IDs in `fields` parameter!

```python
# ❌ WRONG - won't return customFieldData
entries = client.get_datatag_entries(
    datatag_id=3,
    fields="id,key,customFieldData"  # Missing field IDs!
)

# ✅ CORRECT - returns customFieldData
entries = client.get_datatag_entries(
    datatag_id=3,
    fields="id,key,customFieldData,3,4,5,16"  # Include field IDs: 3,4,5,16
)

# Get specific entry
entry = client.get_datatag_entry(
    entry_key=1,
    fields="id,key,customFieldData,3,4,5,16"
)

# Access field values
for field_data in entry.to_dict()['customFieldData']:
    field_id = field_data['field']['id']
    value = field_data['value']
    print(f"Field {field_id}: {value}")
```

### Creating Data Tag Entry

```python
# Create worklog entry
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},  # Date field
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": 4},  # Time period field
            "value": {
                "from": {"time": "19:25"},
                "to": {"time": "22:00"}
            }
        },
        {
            "field": {"id": 5},  # Work type (Directory entry)
            "value": {"id": 20}  # Directory entry key
        },
        {
            "field": {"id": 16},  # Employees
            "value": [{"id": "user:1"}]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    comment_text="Work completed: 2h 35m",
    silent=True
)
```

---

## Working with Directories

### Getting Directory Structure

```python
# Get all directories
response = client._request("POST", "/directory/list", data={
    "offset": 0,
    "pageSize": 100,
    "fields": "id,name,description"
})

directories = response.get("directories", [])

# Get directory entries
response = client._request("POST", "/directory/10/entry/list", data={
    "offset": 0,
    "pageSize": 100,
    "fields": "id,name,key,parentKey,isGroup",
    "entriesOnly": False,
    "groupsOnly": False
})

entries = response.get("directoryEntries", [])
```

### Getting Directory Entries with Custom Fields

⚠️ **IMPORTANT:** To get custom fields, you MUST specify their IDs in `fields` parameter!

```python
# ❌ WRONG - won't return custom fields
response = client._request("POST", "/directory/10/entry/list", data={
    "fields": "id,name,key"  # Missing custom field IDs!
})

# ✅ CORRECT - returns custom fields
response = client._request("POST", "/directory/10/entry/list", data={
    "fields": "id,name,key,53,54",  # Include custom field IDs: 53, 54
    "offset": 0,
    "pageSize": 100
})

entries = response.get("directoryEntries", [])

# Access custom fields
for entry in entries:
    if entry.get('customFieldData'):
        for cf in entry['customFieldData']:
            field_id = cf['field']['id']
            value = cf['value']
            print(f"Custom field {field_id}: {value}")
```

### Getting Custom Fields for Directory

```python
# Get list of custom field IDs for directory
response = client._request("GET", "/customfield/directory/10")
custom_fields = response.get("customfields", [])
# Returns: [{"id": 53}, {"id": 54}]
```

---

## Common Patterns

### Pattern 1: Getting Worklog Entries for Task

```python
# Step 1: Get data tag entries filtered by task
entries = client.get_datatag_entries(
    datatag_id=3,  # Worklog data tag
    filters=[{"type": 2, "operator": "equal", "value": task_id}],
    fields="id,key,customFieldData,3,4,5,16"  # Include field IDs!
)

# Step 2: Parse entry data
for entry in entries:
    entry_dict = entry.to_dict()
    custom_fields = entry_dict.get('customFieldData', [])

    # Find specific fields
    date_field = next((cf for cf in custom_fields if cf['field']['id'] == 3), None)
    time_field = next((cf for cf in custom_fields if cf['field']['id'] == 4), None)
    work_type_field = next((cf for cf in custom_fields if cf['field']['id'] == 5), None)

    if date_field:
        date = date_field['value']['date']
    if time_field:
        time_from = time_field['value']['from']['time']
        time_to = time_field['value']['to']['time']
    if work_type_field:
        work_type_key = work_type_field['value']['id']
```

### Pattern 2: Getting Directory Entry with Rate

```python
# Step 1: Get directory entry with custom fields
response = client._request("POST", "/directory/10/entry/list", data={
    "fields": "id,name,key,53,54",  # Include custom field IDs
    "offset": 0,
    "pageSize": 100
})

entries = response.get("directoryEntries", [])

# Step 2: Find entry by key
entry_key = 20  # "Development"
entry = next((e for e in entries if e.get('key') == entry_key), None)

# Step 3: Extract rate (custom field 54)
if entry and entry.get('customFieldData'):
    rate_field = next(
        (cf for cf in entry['customFieldData'] if cf['field']['id'] == 54),
        None
    )
    if rate_field:
        rate = float(rate_field['value'])
```

### Pattern 3: Creating Worklog with Directory Entry

```python
# Step 1: Get work type directory entry key
# (Assume we know "Development" has key=20)

# Step 2: Create worklog entry
items = [{
    "customFieldData": [
        {"field": {"id": 3}, "value": {"date": "17-11-2025"}},
        {
            "field": {"id": 4},
            "value": {"from": {"time": "19:25"}, "to": {"time": "22:00"}}
        },
        {
            "field": {"id": 5},  # Work type field
            "value": {"id": 20}  # Directory entry key
        },
        {
            "field": {"id": 16},
            "value": [{"id": "user:1"}]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    comment_text="Development work completed"
)
```

---

## Troubleshooting

### Problem: customFieldData is Empty

**Symptom:** Getting data tag entry returns empty `customFieldData`.

**Cause:** Field IDs not specified in `fields` parameter.

**Solution:**
```python
# ❌ Wrong
entry = client.get_datatag_entry(entry_key=1, fields="id,key,customFieldData")

# ✅ Correct
entry = client.get_datatag_entry(
    entry_key=1,
    fields="id,key,customFieldData,3,4,5,16"  # Include field IDs!
)
```

### Problem: Directory Entry Custom Fields Missing

**Symptom:** Getting directory entries doesn't return custom fields.

**Cause:** Custom field IDs not specified in `fields` parameter.

**Solution:**
```python
# ❌ Wrong
response = client._request("POST", "/directory/10/entry/list", data={
    "fields": "id,name,key"
})

# ✅ Correct
response = client._request("POST", "/directory/10/entry/list", data={
    "fields": "id,name,key,53,54"  # Include custom field IDs!
})
```

### Problem: Can't Find Entries for Comment

**Symptom:** `dataTagEntries` field in comment is empty.

**Cause:** PlanFix API doesn't return entries in comment object.

**Solution:** Get entries separately and filter by task:
```python
# Get entries for task
entries = client.get_datatag_entries(
    datatag_id=3,
    filters=[{"type": 2, "operator": "equal", "value": task_id}],
    fields="id,key,customFieldData,3,4,5,16"
)

# Match entries to comments manually if needed
```

### Problem: Don't Know Field IDs

**Solution:** Get Data Tag structure first:
```python
# Get data tag with fields
datatag = client.get_datatag(3, fields="id,name,group,fields")

# Extract field IDs
field_ids = [field['id'] for field in datatag.fields]
# Result: [3, 4, 5, 16]

# Use in query
fields_str = f"id,key,customFieldData,{','.join(map(str, field_ids))}"
entry = client.get_datatag_entry(entry_key=1, fields=fields_str)
```

---

## Examples

### Complete Example: Getting Worklog for Task

```python
from planfix import PlanfixClient, load_config

client = PlanfixClient(load_config())

# Step 1: Get worklog data tag structure
worklog_dt = client.get_datatag(3, fields="id,name,group,fields")
field_ids = [field['id'] for field in worklog_dt.fields]
# Result: [3, 4, 5, 16]

# Step 2: Build fields string
fields_str = f"id,key,customFieldData,{','.join(map(str, field_ids))}"

# Step 3: Get entries for task
task_id = 1732
entries = client.get_datatag_entries(
    datatag_id=3,
    filters=[{"type": 2, "operator": "equal", "value": task_id}],
    fields=fields_str
)

# Step 4: Parse entries
for entry in entries:
    entry_dict = entry.to_dict()
    custom_fields = entry_dict.get('customFieldData', [])

    # Extract values
    date = None
    time_from = None
    time_to = None
    work_type_key = None
    employees = []

    for cf in custom_fields:
        field_id = cf['field']['id']
        value = cf['value']

        if field_id == 3:  # Date
            date = value.get('date')
        elif field_id == 4:  # Time period
            time_from = value.get('from', {}).get('time')
            time_to = value.get('to', {}).get('time')
        elif field_id == 5:  # Work type
            work_type_key = value.get('id')
        elif field_id == 16:  # Employees
            employees = [emp.get('id') for emp in value]

    print(f"Date: {date}, Time: {time_from}-{time_to}, Work Type: {work_type_key}")
```

### Complete Example: Creating Worklog Entry

```python
from planfix import PlanfixClient, load_config

client = PlanfixClient(load_config())

# Create worklog entry
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},  # Date
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": 4},  # Time period
            "value": {
                "from": {"time": "19:25"},
                "to": {"time": "22:00"}
            }
        },
        {
            "field": {"id": 5},  # Work type (Directory entry)
            "value": {"id": 20}  # Directory entry key
        },
        {
            "field": {"id": 16},  # Employees
            "value": [{"id": "user:1"}]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    comment_text="Development work: 2h 35m",
    silent=True
)

print(f"Created comment: {comment.id}")
```

---

## Additional Resources

- [PlanFix API Semantics](planfix_semantics.md) - Detailed semantics documentation
- [API Reference](api-reference.md) - Complete API endpoint documentation
- [AI Agent Usage](ai-agent-usage.md) - Usage examples for automation

---

## Quick Reference

### Field Types

| Type | Name | Example |
|------|------|---------|
| 0 | Line | "Development" |
| 1 | Number | 1.5 |
| 3 | Date | "17-11-2025" |
| 6 | Period of time | `{"from": {"time": "19:25"}, "to": {"time": "22:00"}}` |
| 9 | Directory entry | `{"id": 20}` |
| 14 | List of users | `[{"id": "user:1"}]` |

### Common Endpoints

- `GET /datatag/{id}` - Get data tag structure
- `POST /datatag/list` - List data tags
- `GET /datatag/entry/{key}` - Get data tag entry
- `POST /datatag/{id}/entry/list` - List data tag entries
- `POST /task/{id}/datatags/` - Create data tag entry
- `POST /directory/list` - List directories
- `POST /directory/{id}/entry/list` - List directory entries
- `GET /customfield/directory/{id}` - Get directory custom fields

---

**Last Updated:** 2025-11-18

