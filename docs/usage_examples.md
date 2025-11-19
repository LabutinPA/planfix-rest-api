# Practical Usage Examples for Planfix REST API

> **Goal:** Practical examples for common Planfix API usage scenarios

## Table of Contents

1. [Creating worklog entry](#creating-worklog-entry)
2. [Getting comments with data tags](#getting-comments-with-data-tags)
3. [Working with custom fields](#working-with-custom-fields)
4. [Filtering and searching tasks](#filtering-and-searching-tasks)
5. [Working with directory entries](#working-with-directory-entries)
6. [Creating and updating tasks](#creating-and-updating-tasks)
7. [Working with files in comments](#working-with-files-in-comments)

---

## Creating worklog entry

### Basic example: working with date and time

```python
from planfix import PlanfixClient, load_config

config = load_config('config.json')
client = PlanfixClient(config)

# Create worklog entry (data tag ID 3 - "Actual work time")
# Fields: date (ID 3), time period (ID 4)
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},  # Date
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": 4},  # Time period
            "value": {
                "from": {"time": "19:00"},
                "to": {"time": "21:00"}
            }
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text after creation
if comment.id:
    client.update_task_comment(1732, comment.id, "Work completed: 2h 0m")

print(f"Worklog entry created in comment {comment.id}")
```

### With employee

```python
# Add employee (field ID 16, type 14 - users array)
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": 4},
            "value": {
                "from": {"time": "19:00"},
                "to": {"time": "21:00"}
            }
        },
        {
            "field": {"id": 16},  # Employees (type 14 - array!)
            "value": [
                {"id": "user:1"}  # Array of objects with id
            ]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(1732, comment.id, "Work completed: 2h 0m (17-11-2025)")
```

### With work type (Directory entry)

```python
# Add work type (field ID 5, type 9 - Directory entry)
# Value: {"id": 20} where 20 is directory entry key
items = [{
    "customFieldData": [
        {
            "field": {"id": 3},
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": 4},
            "value": {
                "from": {"time": "19:00"},
                "to": {"time": "21:00"}
            }
        },
        {
            "field": {"id": 5},  # Work type (type 9 - Directory entry)
            "value": {"id": 20}  # Directory entry key (NOT id!)
        },
        {
            "field": {"id": 16},
            "value": [
                {"id": "user:1"}
            ]
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(1732, comment.id, "Development: 2h 0m")
```

### Complete example: getting data tag structure and creating entry

```python
# 1. Get data tag structure to determine field IDs
datatag = client.get_datatag(3, fields="id,name,fields")
print(f"Data tag: {datatag.name}")

# Find field IDs
field_ids = {}
for field in datatag.fields or []:
    field_ids[field['name']] = field['id']
    print(f"  {field['name']}: ID {field['id']}, Type {field['type']}")

# 2. Create entry using found IDs
items = [{
    "customFieldData": [
        {
            "field": {"id": field_ids["Date:"]},
            "value": {"date": "17-11-2025"}
        },
        {
            "field": {"id": field_ids["Time Period:"]},
            "value": {
                "from": {"time": "19:00"},
                "to": {"time": "21:00"}
            }
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(1732, comment.id, "Work completed")
```

---

## Getting comments with data tags

### Get comment with data tags

```python
# Get comment with data tags (analytics)
comment = client.get_comment(
    comment_id=95232274,
    include_data_tags=True
)

if comment.data_tags:
    print(f"Comment {comment.id} contains {len(comment.data_tags)} data tags:")
    for data_tag in comment.data_tags:
        print(f"  - {data_tag['dataTag']['name']} (key: {data_tag['key']})")

        # Get customFieldData for entry
        if 'customFieldData' in data_tag:
            for field_data in data_tag['customFieldData']:
                field_name = field_data['field'].get('name', 'Unknown')
                print(f"    {field_name}: {field_data.get('stringValue', 'N/A')}")
```

### Get all task comments with data tags

```python
# Get all task comments with data tags
comments = client.get_task_comments(
    task_id=1732,
    include_data_tags=True,
    page_size=100
)

# Find comments with worklog entries
for comment in comments:
    if comment.data_tags:
        for data_tag in comment.data_tags:
            if data_tag['dataTag']['id'] == 3:  # Worklog data tag
                print(f"Worklog in comment {comment.id}:")
                print(f"  Description: {comment.description}")
                print(f"  Entry key: {data_tag['key']}")
```

### Get data tag entries for task

```python
# Get all worklog entries for task
entries = client.get_datatag_entries(
    datatag_id=3,  # Worklog data tag
    filters=[
        {"type": 2, "operator": "equal", "value": 1732}  # Filter by task
    ],
    fields="id,key,customFieldData,3,4,5,16"  # IMPORTANT: include field IDs!
)

for entry in entries:
    print(f"Entry key: {entry.key}")
    if entry.custom_field_data:
        for field_data in entry.custom_field_data:
            field_name = field_data['field'].get('name', 'Unknown')
            print(f"  {field_name}: {field_data.get('stringValue', 'N/A')}")
```

---

## Working with custom fields

### Get customFieldData for data tag entry

**IMPORTANT:** To get `customFieldData`, you must explicitly specify field IDs in the `fields` parameter!

```python
# ❌ DOESN'T WORK - customFieldData will be empty
entry = client.get_datatag_entry(
    entry_key=1,
    fields="id,key,customFieldData"
)
print(entry.custom_field_data)  # []

# ✅ WORKS - need to specify field IDs
entry = client.get_datatag_entry(
    entry_key=1,
    fields="id,key,customFieldData,3,4,5,16"  # Field IDs: 3,4,5,16
)
print(entry.custom_field_data)  # Filled with data
```

### Get data tag structure to determine field IDs

```python
# Get data tag structure with fields
datatag = client.get_datatag(3, fields="id,name,fields")

# Extract field IDs
field_ids = []
for field in datatag.fields or []:
    field_ids.append(str(field['id']))
    print(f"Field '{field['name']}': ID {field['id']}, Type {field['type']}")

# Use field IDs to get customFieldData
fields_param = f"id,key,customFieldData,{','.join(field_ids)}"
entry = client.get_datatag_entry(entry_key=1, fields=fields_param)
```

### Working with directory entries and custom fields

```python
# Get directory entries with custom fields
# IMPORTANT: Need to specify custom field IDs in fields!
entries = client.get_directory_entries(
    directory_id=10,
    fields="id,name,key,customFieldData,53,54"  # 53,54 - custom field IDs
)

for entry in entries:
    print(f"Entry: {entry.name} (key: {entry.key})")
    if entry.custom_field_data:
        for field_data in entry.custom_field_data:
            field_name = field_data['field'].get('name', 'Unknown')
            print(f"  {field_name}: {field_data.get('stringValue', 'N/A')}")
```

---

## Filtering and searching tasks

### Search tasks by name

```python
# Search tasks by name
tasks = client.get_tasks(
    filters=[
        {
            "type": 1,  # Filter type: task name
            "operator": "like",  # Operator: contains
            "value": "development"
        }
    ],
    page_size=50
)

for task in tasks:
    print(f"Task {task.id}: {task.name}")
```

### Search tasks by project

```python
# Search tasks in specific project
tasks = client.get_tasks(
    filters=[
        {
            "type": 5,  # Filter type: project
            "operator": "equal",
            "value": 12345  # Project ID
        }
    ],
    page_size=50
)
```

### Search tasks by status

```python
# Search tasks by status
tasks = client.get_tasks(
    filters=[
        {
            "type": 10,  # Filter type: status
            "operator": "equal",
            "value": 100  # Status ID
        }
    ],
    page_size=50
)
```

### Combined filters

```python
# Search tasks with multiple conditions
tasks = client.get_tasks(
    filters=[
        {
            "type": 5,  # Project
            "operator": "equal",
            "value": 12345
        },
        {
            "type": 10,  # Status
            "operator": "equal",
            "value": 100
        },
        {
            "type": 1,  # Name
            "operator": "like",
            "value": "development"
        }
    ],
    page_size=50
)
```

### Pagination

```python
# Get all tasks with pagination
all_tasks = []
offset = 0
page_size = 100

while True:
    tasks = client.get_tasks(
        offset=offset,
        page_size=page_size
    )

    if not tasks:
        break

    all_tasks.extend(tasks)
    offset += page_size

    if len(tasks) < page_size:
        break

print(f"Total tasks found: {len(all_tasks)}")
```

---

## Working with directory entries

### Get directory entries list

```python
# Get entries from directory
entries = client.get_directory_entries(
    directory_id=10,  # Directory ID "Work Types"
    fields="id,name,key"
)

for entry in entries:
    print(f"Entry: {entry.name} (key: {entry.key})")
    if entry.is_group:
        print("  [Group]")
```

### Get directory entries with custom fields

```python
# Get entries with custom fields
# First need to find custom field IDs
custom_fields = client.get_custom_fields(
    object_type=4,  # Object type: Directory entry
    directory_id=10
)

field_ids = [str(field['id']) for field in custom_fields]
fields_param = f"id,name,key,customFieldData,{','.join(field_ids)}"

entries = client.get_directory_entries(
    directory_id=10,
    fields=fields_param
)

for entry in entries:
    print(f"Entry: {entry.name}")
    if entry.custom_field_data:
        for field_data in entry.custom_field_data:
            print(f"  {field_data['field']['name']}: {field_data.get('stringValue', 'N/A')}")
```

### Using directory entry in data tag entry

```python
# Create data tag entry with reference to directory entry
# Field type 9 (Directory entry) requires format: {"id": <key>}
items = [{
    "customFieldData": [
        {
            "field": {"id": 5},  # Field "Work Type" (type 9)
            "value": {"id": 20}  # Directory entry key (NOT id!)
        }
    ]
}]

comment = client.add_task_datatag_entry(
    task_id=1732,
    datatag_id=3,
    items=items,
    silent=True
)

# Add comment text
if comment.id:
    client.update_task_comment(1732, comment.id, "Work completed")
```

---

## Creating and updating tasks

### Create task

```python
# Simple task
task = client.create_task({
    'name': 'New task',
    'description': 'Task description'
})

# Task with project and responsible
task = client.create_task({
    'name': 'Implement feature X',
    'description': 'Detailed task description',
    'project': {'id': 12345},
    'responsible': {'id': 'user:1'}
})
```

### Create task with HTML formatting

```python
from planfix import format_text_for_planfix

# Use format_text_for_planfix for simple text
task = client.create_task({
    'name': 'Task with formatting',
    'description': format_text_for_planfix("""
        Requirements:
        - Item 1
        - Item 2
        - Item 3
    """)
})

# Or use HTML directly
task = client.create_task({
    'name': 'Task with HTML',
    'description': '''
        <h2>Header</h2>
        <p><strong>Important:</strong> Task text</p>
        <ul>
            <li>Item 1</li>
            <li>Item 2</li>
        </ul>
    '''
})
```

### Update task

```python
# Update task without notifications (silent mode)
task = client.update_task(
    task_id=12345,
    task_data={
        'name': 'Updated name',
        'description': 'Updated description'
    },
    silent=True  # Without notifications
)

# Update only name
task = client.update_task(
    task_id=12345,
    task_data={
        'name': 'New name'
    },
    silent=True
)
```

### Update task status

```python
# Update task status
task = client.update_task(
    task_id=12345,
    task_data={
        'status': {'id': 200}  # New status ID
    },
    silent=True
)
```

---

## Working with files in comments

### Add comment with file

**Note:** File upload via API requires separate endpoint `POST /file/upload`.
After uploading file, you need to get its ID and use it in comment.

```python
# 1. Upload file (example request structure)
# POST /file/upload
# Content-Type: multipart/form-data
# file: <file>

# 2. Use file ID in comment
comment = client.add_task_comment(
    task_id=12345,
    text='Comment with file',
    files=[{'id': 123456}]  # Uploaded file ID
)
```

### Get comments with files

```python
# Get comments with files
comments = client.get_task_comments(
    task_id=12345,
    fields="id,description,files"  # Include files field
)

for comment in comments:
    if comment.files:
        print(f"Comment {comment.id} contains files:")
        for file in comment.files:
            print(f"  - {file.get('name', 'Unknown')} (ID: {file.get('id')})")
```

---

## Common patterns

### Get full task information

```python
# Get task with all fields
task = client.get_task(
    task_id=12345,
    fields="id,name,description,status,project,responsible,dateTime,checklist"
)

print(f"Task: {task.name}")
print(f"Status: {task.status.get('name') if task.status else 'N/A'}")
print(f"Project: {task.project.get('name') if task.project else 'N/A'}")
```

### Get comments with data tags and files

```python
# Get comments with all data
comments = client.get_task_comments(
    task_id=12345,
    fields="id,description,owner,dateTime,dataTags,files",
    include_data_tags=True
)

for comment in comments:
    print(f"Comment {comment.id}: {comment.description}")

    if comment.data_tags:
        print(f"  Data tags: {len(comment.data_tags)}")

    if comment.files:
        print(f"  Files: {len(comment.files)}")
```

### Error handling

```python
from planfix import PlanfixClient, load_config
import requests

config = load_config('config.json')
client = PlanfixClient(config)

try:
    task = client.get_task(12345)
except ValueError as e:
    # API error (invalid token, task not found, etc.)
    print(f"API error: {e}")
except requests.RequestException as e:
    # HTTP error (network, timeout, etc.)
    print(f"HTTP error: {e}")
except Exception as e:
    # Other errors
    print(f"Unexpected error: {e}")
```

---

## Important notes

### customFieldData fields require explicit ID specification

**CRITICALLY IMPORTANT:** To get `customFieldData` in data tag entries and directory entries, you must explicitly specify field IDs in the `fields` parameter:

```python
# ❌ Doesn't work
fields="id,key,customFieldData"

# ✅ Works
fields="id,key,customFieldData,3,4,5,16"  # Field IDs: 3,4,5,16
```

### Directory entry uses key, not id

When creating data tag entry with field type 9 (Directory entry), use directory entry `key`, not `id`:

```python
# ✅ Correct
{"field": {"id": 5}, "value": {"id": 20}}  # 20 is key, not id!

# ❌ Incorrect
{"field": {"id": 5}, "value": {"id": 123}}  # Using id instead of key
```

### Field type 14 (Users) requires array

When working with field type 14 (Users/Employees), value must be an array:

```python
# ✅ Correct
{"field": {"id": 16}, "value": [{"id": "user:1"}]}

# ❌ Incorrect
{"field": {"id": 16}, "value": {"id": "user:1"}}
```

---

