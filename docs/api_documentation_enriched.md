# Planfix REST API - Complete Enriched Documentation

> **Source:** Swagger JSON (v1.3.9)
> **Last Updated:** 2025-01-27

This document contains complete API reference with all fields, parameters, examples, and detailed descriptions extracted from Swagger JSON.

**Total endpoints:** 106

## Comments

### DELETE /comment/{id}

**Summary:** Delete comment

**Description:** This method lets you delete a comment by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of comment


#### Responses

**200** - OK


---

### GET /comment/{id}

**Summary:** Get comment by number

**Description:** This method lets you get a comment by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of comment

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, dateTime, type, fromType, description, task, project, contact, owner, isDeleted, isPinned, isHidden, isNotRead, recipients, reminders, dataTags, files, changeTaskStartDate, changeTaskExpectDate, changeStatus, sourceObjectId, sourceDataVersion
  - Example: `description,dateTime,10`
  - **Available fields:** `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, `dataTags`, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (query)
  - Unique identifier of external application


#### Responses

**200** - Successful operation


#### Available Fields

**Important:** **`dataTags`**, **`files`**, **`recipients`**

`changeStatus`, `changeTaskExpectDate`, `changeTaskStartDate`, `contact`, `dataTags`, `dateTime`, `description`, `files`, `fromType`, `isDeleted`, `isHidden`, `isNotRead`, `isPinned`, `owner`, `project`, `recipients`, `reminders`, `sourceDataVersion`, `sourceObjectId`, `task`, `type`

---

## Contact

### GET /contact/groups

**Summary:** Get list of contact groups

**Description:** This method lets you get a list of all company groups

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited description:  *Possible:* id, name
  - Example: `id,name`


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "groups": [
    {
      "id": 1,
      "name": "My contact group"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


---

### GET /contact/templates

**Summary:** Get list of contact or company templates

**Description:** This method lets you get a list of all contact or company templates

#### Parameters

- **`offset`** (query)
  - Offset from beginning of list

- **`pageSize`** (query)
  - Size of requested list

- **`isCompany`** (query)
  - True for companies / false for contacts

- **`sourceId`** (query)
  - Unique identifier of external application

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, template, object, name, midname, lastname, gender, description, address, site, email, additionalEmailAddresses, skype, telegramId, telegram, facebook, instagram, vk, position, group, isCompany, isDeleted, birthDate, dateOfLastUpdate, supervisors, phones, companies, contacts, files, sourceObjectId, sourceDataVersion
  - **Available fields:** `template`, `object`, `name`, `midname`, `lastname`, `gender`, `description`, `address`, `site`, `email`, `additionalEmailAddresses`, `skype`, `telegramId`, `telegram`, `facebook`, `instagram`, `vk`, `position`, `group`, `isCompany`, `isDeleted`, `birthDate`, `dateOfLastUpdate`, `supervisors`, `phones`, `companies`, `contacts`, `files`, `sourceObjectId`, `sourceDataVersion`


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "templates": [
    {
      "id": 1,
      "name": "My contact template"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


#### Available Fields

**Important:** **`files`**

`additionalEmailAddresses`, `address`, `birthDate`, `companies`, `contacts`, `dateOfLastUpdate`, `description`, `email`, `facebook`, `files`, `gender`, `group`, `instagram`, `isCompany`, `isDeleted`, `lastname`, `midname`, `name`, `object`, `phones`, `position`, `site`, `skype`, `sourceDataVersion`, `sourceObjectId`, `supervisors`, `telegram`, `telegramId`, `template`, `vk`

---

### GET /contact/{id}

**Summary:** Get contact by number

**Description:** This method lets you get a contact or company by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, template, name, midname, lastname, gender, description, address, site, email, additionalEmailAddresses, skype, telegramId, telegram, facebook, instagram, vk, position, group, isCompany, isDeleted, birthDate, createdDate, dateOfLastUpdate, supervisors, phones, companies, contacts, files, dataTags, sourceObjectId, sourceDataVersion
  - Example: `id,name,midname,lastname,description,10`
  - **Available fields:** `template`, `name`, `midname`, `lastname`, `gender`, `description`, `address`, `site`, `email`, `additionalEmailAddresses`, `skype`, `telegramId`, `telegram`, `facebook`, `instagram`, `vk`, `position`, `group`, `isCompany`, `isDeleted`, `birthDate`, `createdDate`, `dateOfLastUpdate`, `supervisors`, `phones`, `companies`, `contacts`, `files`, `dataTags`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (query)
  - Unique identifier of external application


#### Responses

**200** - Successful operation

**Example: example for fields: name,midname**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "name": "Ivan",
    "midname": "Ivanovich"
  }
}
```

**Example: example for fields: name,email,additionalEmailAddresses**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "name": "Ivan",
    "email": "ivan@mail.com",
    "additionalEmailAddresses": [
      "ivan_additional_1@mail.com",
      "ivan_additional_2@mail.com"
    ]
  }
}
```

**Example: example for fields: name,files**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "name": "Ivan",
    "files": [
      {
        "id": 10,
        "size": 1024,
        "name": "My first file"
      },
      {
        "id": 20,
        "size": 2048,
        "name": "My second file"
      }
    ]
  }
}
```

**Example: example for field: dataTags**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "dataTags": [
      {
        "dataTag": {
          "id": 10,
          "name": "My first data tag"
        },
        "key": 1
      },
      {
        "dataTag": {
          "id": 20,
          "name": "My second data tag"
        },
        "key": 1
      }
    ]
  }
}
```

**Example: example for fields: name,midname,lastname,10 (id contact custom field type Line)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "name": "Ivan",
    "midname": "Ivanovich",
    "lastname": "Ivanov",
    "customFieldData": [
      {
        "field": {
          "id": 10,
          "name": "My test string field",
          "type": 0,
          "objectType": 1
        },
        "value": "Test value"
      }
    ]
  }
}
```

**Example: example for fields: name,birthDate,20 (id contact custom field type Number)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "name": "Ivan",
    "birthDate": {
      "date": "01-12-1995",
      "time": "00:00",
      "datetime": "1995-12-01T00:00Z"
    },
    "customFieldData": [
      {
        "field": {
          "id": 20,
          "name": "My test number field",
          "type": 1,
          "objectType": 1
        },
        "value": 99
      }
    ]
  }
}
```

**Example: example for fields: phones,30 (id contact custom field type Date)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "phones": [
      {
        "number": "89643752416",
        "maskedNumber": "+8 (964) 375-24-16",
        "type": 1
      },
      {
        "number": "84953752416",
        "maskedNumber": "+8 (495) 375-24-16",
        "type": 2
      }
    ],
    "customFieldData": [
      {
        "field": {
          "id": 30,
          "name": "My test date field",
          "type": 3,
          "objectType": 1
        },
        "value": {
          "date": "11-11-2021",
          "time": "00:00",
          "datetime": "2021-11-11T00:00Z"
        }
      }
    ]
  }
}
```

**Example: example for field: 40 (id contact custom field type Time)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 40,
          "name": "My test time field",
          "type": 4,
          "objectType": 1
        },
        "value": {
          "time": "17:50"
        }
      }
    ]
  }
}
```

**Example: example for field: 50 (id contact custom field type Date and time)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 50,
          "name": "My test date and time field",
          "type": 5,
          "objectType": 1
        },
        "value": {
          "date": "21-12-2021",
          "time": "12:15"
        }
      }
    ]
  }
}
```

**Example: example for field: 60 (id contact custom field type Period of time)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 60,
          "name": "My test time period field",
          "type": 6,
          "objectType": 1
        },
        "value": {
          "from": {
            "time": "01:15"
          },
          "to": {
            "time": "04:40"
          }
        }
      }
    ]
  }
}
```

**Example: example for field: 70 (id contact custom field type Checkbox)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 70,
          "name": "My test checkbox field",
          "type": 7,
          "objectType": 1
        },
        "value": true
      }
    ]
  }
}
```

**Example: example for field: 80 (id contact custom field type List)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 80,
          "name": "My test enum field",
          "type": 8,
          "objectType": 1
        },
        "value": "Enum value"
      }
    ]
  }
}
```

**Example: example for field: 90 (id contact custom field type Directory entry)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 90,
          "name": "My test directory entry field",
          "type": 9,
          "objectType": 1,
          "directoryId": 10
        },
        "value": {
          "id": 2,
          "value": "Item value"
        }
      }
    ]
  }
}
```

**Example: example for field: 100 (id contact custom field type Contact)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 100,
          "name": "My test counterparty field",
          "type": 10,
          "objectType": 1
        },
        "value": {
          "id": "contact:5",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 110 (id contact custom field type Employee)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 110,
          "name": "My test employee field",
          "type": 11,
          "objectType": 1
        },
        "value": {
          "id": "user:3",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 120 (id contact custom field type Counterparty)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 120,
          "name": "My test counterparty field",
          "type": 12,
          "objectType": 1
        },
        "value": {
          "id": "contact:10",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 130 (id contact custom field type Group, employee, or contact)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 130,
          "name": "My test group, employee, or contact field",
          "type": 13,
          "objectType": 1
        },
        "value": {
          "id": "user:1",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 140 (id contact custom field type List of users)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 140,
          "name": "My test list of users field",
          "type": 14,
          "objectType": 1
        },
        "value": [
          {
            "id": "user:1",
            "name": "Petrov Petr"
          },
          {
            "id": "contact:7",
            "name": "Ivanov Ivan"
          },
          {
            "id": "group:5",
            "name": "Work group"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 150 (id contact custom field type Set of directory values)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 150,
          "name": "My test set of directory values field",
          "type": 15,
          "objectType": 1,
          "directoryId": 10
        },
        "value": [
          {
            "id": 1,
            "value": "Item value one"
          },
          {
            "id": 2,
            "value": "Item value two"
          },
          {
            "id": 3,
            "value": "Item value three"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 160 (id contact custom field type Task)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 160,
          "name": "My test task field",
          "type": 16,
          "objectType": 1
        },
        "value": {
          "id": 111,
          "name": "My task"
        }
      }
    ]
  }
}
```

**Example: example for field: 170 (id contact custom field type Task set)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 170,
          "name": "My test task set field",
          "type": 17,
          "objectType": 1
        },
        "value": [
          {
            "id": 111,
            "name": "My task 1"
          },
          {
            "id": 112,
            "name": "My task 2"
          },
          {
            "id": 113,
            "name": "My task 3"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 200 (id contact custom field type Set of values)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 200,
          "name": "My test set of values field",
          "type": 20,
          "objectType": 1
        },
        "value": [
          "First element",
          "Two element",
          "Three element"
        ]
      }
    ]
  }
}
```

**Example: example for field: 210 (id contact custom field type Files)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 210,
          "name": "My test files field",
          "type": 21,
          "objectType": 1
        },
        "value": [
          204308,
          205305
        ]
      }
    ]
  }
}
```

**Example: example for field: 220 (id contact custom field type Project)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 220,
          "name": "My test project field",
          "type": 22,
          "objectType": 1
        },
        "value": {
          "id": 5,
          "name": "My project"
        }
      }
    ]
  }
}
```

**Example: example for field: 230 (id contact custom field type Data tag summaries)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 230,
          "name": "My test data tag summaries field",
          "type": 23,
          "objectType": 1
        },
        "value": {
          "id": 1.2
        }
      }
    ]
  }
}
```

**Example: example for field: 240 (id contact custom field type Calculated field)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 240,
          "name": "My test calculated field",
          "type": 24,
          "objectType": 1
        },
        "value": {
          "id": "Formula result"
        }
      }
    ]
  }
}
```

**Example: example for field: 250 (id contact custom field type Location)**

```json
{
  "result": "success",
  "contact": {
    "id": 12,
    "customFieldData": [
      {
        "field": {
          "id": 250,
          "name": "My test location field",
          "type": 25,
          "objectType": 1
        },
        "value": {
          "address": "New York",
          "longitude": 40.71041692830323,
          "latitude": -74.00097407111207
        }
      }
    ]
  }
}
```


**404** - Contact not found

**Example: example**

```json
{
  "result": "fail",
  "code": 2000,
  "error": "Contact not found by id 1"
}
```


#### Available Fields

**Important:** **`dataTags`**, **`files`**

`additionalEmailAddresses`, `address`, `birthDate`, `companies`, `contacts`, `createdDate`, `dataTags`, `dateOfLastUpdate`, `description`, `email`, `facebook`, `files`, `gender`, `group`, `instagram`, `isCompany`, `isDeleted`, `lastname`, `midname`, `name`, `phones`, `position`, `site`, `skype`, `sourceDataVersion`, `sourceObjectId`, `supervisors`, `telegram`, `telegramId`, `template`, `vk`

---

### GET /contact/{id}/files

**Summary:** Get contact files

**Description:** This method lets you get contatc files

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`onlyFromDescription`** (query)
  - Flag to get files from description only


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "files": [
    {
      "id": 10,
      "size": 1024,
      "name": "My first file"
    },
    {
      "id": 20,
      "size": 2048,
      "name": "My second file"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


---

### POST /contact/

**Summary:** Create contact or company

**Description:** This method lets you create a new contact or company

#### Request Body

**Examples:**

**example create contact:**

```json
{
  "template": {
    "id": 1
  },
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "gender": "Male",
  "description": "Descritption for contact",
  "address": "Cosima 123 High Street, Apt. 16 City, ST 12345",
  "site": "https://ivan.ivanow.com",
  "email": "ivan@mail.com",
  "skype": "ivan-ivanov",
  "position": "sales manager",
  "group": {
    "id": 1
  },
  "isCompany": false,
  "isDeleted": false,
  "birthDate": {
    "date": "01-12-1990"
  },
  "phones": [
    {
      "number": "89643752416",
      "type": 1
    }
  ],
  "companies": [],
  "contacts": [],
  "customFieldData": []
}
```

**example create contact, set files:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "files": [
    {
      "id": 10
    },
    {
      "id": 15
    }
  ]
}
```

**example create contact, set supervisors:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "supervisors": {
    "users": [
      {
        "id": "user:22"
      }
    ],
    "groups": []
  }
}
```

**example create company, set contacts:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Test Ltd",
  "isCompany": true,
  "contacts": [
    {
      "id": 5
    }
  ]
}
```

**example create contact, set companies:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "companies": [
    {
      "id": 10
    }
  ]
}
```

**example create contact with set field: custom field type Line:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test string"
    }
  ]
}
```

**example create contact with set field: custom field type Number:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example create contact with set field: custom field type Date:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example create contact with set field: custom field type Time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example create contact with set field from string: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example create contact with set field from object: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example create contact with set field: custom field type Period of time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example create contact with set field: custom field type Checkbox:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example create contact with set field: custom field type List:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example create contact with set field: custom field type Directory entry:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    }
  ]
}
```

**example create contact with set field: custom field type Contact by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example create contact with set field: custom field type Contact by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create contact with set field: custom field type Employee by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example create contact with set field: custom field type Employee by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example create contact with set field: custom field type Counterparty by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example create contact with set field: custom field type Counterparty by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example create contact with set field: custom field type Group, employee, or contact:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example create contact with set field: custom field type List of users:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Set of directory values:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Task:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example create contact with set field: custom field type Task set:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Set of values:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Files:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Project:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create contact with set field: custom field type Location:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```

**example create contact and set integrations data:**

```json
{
  "template": {
    "id": 1
  },
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "telegramId": "0123456789",
  "telegram": "https://t.me/telegram_username",
  "facebook": "https://facebook.com/0123456789",
  "vk": "https://vk.com/id0123456789",
  "instagram": "https://www.instagram.com/instagram_username"
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 2001,
  "error": "Rest API error"
}
```


---

### POST /contact/filters

**Summary:** Get list contact filters

**Description:** This method lets you get list contact filters

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "filters": [
    {
      "id": ":contact",
      "name": "Contacts"
    },
    {
      "id": ":company",
      "name": "Companies"
    },
    {
      "id": "4115",
      "name": "My custom filter",
      "owner": {
        "id": "user:1",
        "name": "John"
      }
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /contact/import

**Summary:** Import contact list

**Description:** This method lets you import a list of companies or contacts into Planfix

#### Request Body

**Properties:**

- **`silent`** (boolean)
  - Silent mode

- **`sourceId`** (string)

- **`contactTemplateId`** (integer)

- **`companyTemplateId`** (integer)

- **`optionImportDuplicate`** (string)
  - Enum: ignore, update, none

- **`optionImportUniqueField`** (string)
  - Enum: email-phone-name-ifnot, email-phone-name, email-phone, phone, name, email-and-phone-and-name, number, custom  OR custom:{fieldId}

- **`optionImportUniqueDefaultField`** (string)
  - Enum: name, email-phone-name

- **`contacts`** (array)


**Examples:**

**example import contact:**

```json
{
  "silent": "false,",
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
      "sourceDataVersion": "AADJIgAAAAA=",
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "gender": "Male",
      "description": "Description for contact",
      "address": "Cosima 123 High Street, Apt. 16 City, ST 12345",
      "site": "https://ivan.ivanow.com",
      "email": "ivan@mail.com",
      "skype": "ivan-ivanov",
      "position": "manager",
      "group": {
        "id": 1
      },
      "isCompany": false,
      "isDeleted": false,
      "birthDate": {
        "date": "01-12-1900"
      },
      "phones": [
        {
          "number": "89643752416",
          "type": 1
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Line:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test string"
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Number:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 20
          },
          "value": 99
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Date:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 30
          },
          "value": {
            "date": "11-11-2021"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Time:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 40
          },
          "value": {
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field from string: custom field type Date and time:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": "21-12-2021 12:15:00"
        }
      ]
    }
  ]
}
```

**example import contact with set field from object: custom field type Date and time:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": {
            "date": "21-12-2021",
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Period of time:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 60
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Checkbox:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 70
          },
          "value": true
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type List:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 80
          },
          "value": "Enum value"
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Directory entry:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 2
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Contact by prefixedId:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": "contact:5"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Contact by id:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Employee by prefixedId:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": "user:3"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Employee by id:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": 3
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Counterparty by prefixedId:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": "contact:10"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Counterparty by id:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": 10
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Group, employee, or contact:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 130
          },
          "value": {
            "id": "group:1"
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type List of users:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 140
          },
          "value": [
            {
              "id": "user:1"
            },
            {
              "id": "contact:7"
            },
            {
              "id": "group:5"
            }
          ]
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Set of directory values:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 150
          },
          "value": [
            {
              "id": 1
            },
            {
              "id": 2
            },
            {
              "id": 3
            }
          ]
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Task:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 160
          },
          "value": {
            "id": 111
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Task set:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 170
          },
          "value": [
            {
              "id": 111
            },
            {
              "id": 112
            },
            {
              "id": 113
            }
          ]
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Set of values:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 200
          },
          "value": [
            "First element"
          ]
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Files:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 210
          },
          "value": [
            204308,
            205305
          ]
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Project:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 220
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**example import contact with set field: custom field type Location:**

```json
{
  "contactTemplateId": 1,
  "companyTemplateId": 2,
  "optionImportDuplicate": "update",
  "optionImportUniqueField": "custom:36",
  "optionImportUniqueDefaultField": "name",
  "contacts": [
    {
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "customFieldData": [
        {
          "field": {
            "id": 250
          },
          "value": {
            "address": "New York",
            "longitude": 40.71041692830323,
            "latitude": -74.00097407111207
          }
        }
      ]
    }
  ]
}
```


#### Responses

**201** - Created


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error, not valid JSON: reason"
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 2001,
  "error": "Rest API error"
}
```


---

### POST /contact/list

**Summary:** Get list of contacts and companies

**Description:** This method lets you get a list of contacts and companies

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`filterId`** (string)
  - Id for contact filter, get list by method '/contact/filters'

- **`filters`** (array)

- **`isCompany`** (boolean)
  - True for companies / false for contacts

- **`onlyChanged`** (boolean)
  - Flag for retrieving only data modified since last sync with external application

- **`prefixedId`** (boolean)
  - Flag for retrieving id with a prefix

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited. <br>*Possible for system fields:* id, template, name, midname, lastname, gender, description, address, site, email, additionalEmailAddresses, skype, telegramId, telegram, facebook, instagram, vk, position, group, isCompany, isDeleted, birthDate, createdDate, dateOfLastUpdate, supervisors, phones, companies, contacts, files, sourceObjectId, sourceDataVersion
  - **Available fields:** `template`, `name`, `midname`, `lastname`, `gender`, `description`, `address`, `site`, `email`, `additionalEmailAddresses`, `skype`, `telegramId`, `telegram`, `facebook`, `instagram`, `vk`, `position`, `group`, `isCompany`, `isDeleted`, `birthDate`, `createdDate`, `dateOfLastUpdate`, `supervisors`, `phones`, `companies`, `contacts`, `files`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (string)
  - Unique identifier of external application


**Examples:**

**example: without filter:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,description",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**example: to get an id with a prefix:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "prefixedId": true,
  "fields": "id"
}
```

**example: filter by create date greater yesterday:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filterId": "contact",
  "filters": [
    {
      "type": 12,
      "operator": "gt",
      "value": {
        "dateType": "yesterday"
      }
    }
  ],
  "fields": "id,name,midname,lastname"
}
```

**example: filter by birth day with year :**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filterId": "contact",
  "filters": [
    {
      "type": 4223,
      "operator": "equal",
      "value": {
        "dateType": "otherDate",
        "dateValue": "01-12-1995"
      }
    }
  ],
  "fields": "id,name,midname,lastname,birthDate"
}
```

**example: filter by group:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,group",
  "filters": [
    {
      "type": 4008,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by phone:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,phones",
  "filters": [
    {
      "type": 4003,
      "operator": "equal",
      "value": "+1052456789"
    }
  ]
}
```

**example: filter by part of email:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,email",
  "filters": [
    {
      "type": 4005,
      "operator": "equal",
      "value": "contact@email.com"
    }
  ]
}
```

**example: filter by email:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,email",
  "filters": [
    {
      "type": 4026,
      "operator": "equal",
      "value": "contact_test@email.com"
    }
  ]
}
```

**example: filter by birth date without year:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,birthDate",
  "filters": [
    {
      "type": 4011,
      "operator": "equal",
      "value": {
        "dateType": "otherDate",
        "dateValue": "01-12-1900"
      }
    }
  ]
}
```

**example: filter by position:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,position",
  "filters": [
    {
      "type": 4002,
      "operator": "equal",
      "value": "manager"
    }
  ]
}
```

**example: filter by gender:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,gender",
  "filters": [
    {
      "type": 4019,
      "operator": "equal",
      "value": "Male"
    }
  ]
}
```

**example: filter by part of name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 4001,
      "operator": "equal",
      "value": "Ivanov Ivan Ivanovich"
    }
  ]
}
```

**example: filter by first name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 4014,
      "operator": "equal",
      "value": "Ivan"
    }
  ]
}
```

**example: filter by middle name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 4222,
      "operator": "equal",
      "value": "Ivanovich"
    }
  ]
}
```

**example: filter by last name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 4015,
      "operator": "equal",
      "value": "Ivanov"
    }
  ]
}
```

**example: filter by telegramUsername:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,telegram",
  "filters": [
    {
      "type": 4226,
      "operator": "equal",
      "value": "my-telegram-username"
    }
  ]
}
```

**example: filter by telegramId:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,telegramId",
  "filters": [
    {
      "type": 4234,
      "operator": "equal",
      "value": 123456
    }
  ]
}
```

**example: filter by number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 4231,
      "operator": "equal",
      "value": 1
    }
  ],
  "fields": "id,name"
}
```

**example: filter by some numbers:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 4231,
      "operator": "equal",
      "value": [
        1,
        2,
        3
      ]
    }
  ],
  "fields": "id,name"
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,87",
  "filters": [
    {
      "type": 4101,
      "operator": "equal",
      "value": "Test string value",
      "field": 87
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,15",
  "filters": [
    {
      "type": 4113,
      "field": 15,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,10",
  "filters": [
    {
      "type": 4109,
      "field": 10,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,20",
  "filters": [
    {
      "type": 4107,
      "field": 20,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Set of directory values:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,21",
  "filters": [
    {
      "type": 4114,
      "field": 21,
      "operator": "equal",
      "value": "47;48;50"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 4108,
      "operator": "equal",
      "value": "contact:15",
      "field": 87
    }
  ],
  "onlyChanged": false,
  "fields": "id,name,lastname,87"
}
```

**example: filter by custom field List:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,11",
  "filters": [
    {
      "type": 4106,
      "field": 11,
      "operator": "equal",
      "value": "Main"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,5",
  "filters": [
    {
      "type": 4102,
      "field": 5,
      "operator": "equal",
      "value": 999
    }
  ]
}
```

**example: filter by custom field Group, employee or contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,96",
  "filters": [
    {
      "type": 4112,
      "field": 96,
      "operator": "equal",
      "value": "group:5"
    }
  ]
}
```

**example: filter by custom field Checkbox:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,97",
  "filters": [
    {
      "type": 4105,
      "field": 97,
      "operator": "equal",
      "value": true
    }
  ]
}
```

**example: filter by custom field Task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,50",
  "filters": [
    {
      "type": 4115,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,50",
  "filters": [
    {
      "type": 4117,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,5",
  "filters": [
    {
      "type": 4110,
      "field": 5,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Date and Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,3,5",
  "filters": [
    {
      "type": 4103,
      "field": 3,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-12-2022",
        "dateTo": "17-12-2022"
      }
    },
    {
      "type": 9109,
      "field": 5,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by data tag entry value with custom field String:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 93,
      "operator": "equals",
      "value": "Test value",
      "subfilter": {
        "dataTagId": 6,
        "filter": {
          "type": 3108,
          "field": 20
        }
      }
    }
  ],
  "fields": "id,name,dataTags"
}
```

**example: filter by data tag entry value with custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 93,
      "operator": "equals",
      "value": 1,
      "subfilter": {
        "dataTagId": 6,
        "filter": {
          "type": 3105,
          "field": 110
        }
      }
    }
  ],
  "fields": "id,name,dataTags"
}
```


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "contacts": [
    {
      "id": 1,
      "template": {
        "id": 1
      },
      "sourceObjectId": "",
      "sourceDataVersion": "",
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "gender": "Male",
      "description": "Description for contact",
      "address": "Cosima 123 High Street, Apt. 16 City, ST 12345",
      "site": "https://ivan.ivanow.com",
      "email": "ivan@mail.com",
      "additionalEmailAddresses": [
        "ivan_additional_1@mail.com",
        "ivan_additional_2@mail.com"
      ],
      "skype": "ivan-ivanov",
      "group": {
        "id": 1,
        "name": "Workers"
      },
      "isCompany": false,
      "isDeleted": false,
      "birthDate": {
        "date": "01-12-1990",
        "time": "00:00",
        "datetime": "1990-12-01T00:00Z"
      },
      "dateOfLastUpdate": {
        "date": "10-11-2021",
        "time": "14:16",
        "datetime": "2021-11-10T14:16Z"
      },
      "phones": [
        {
          "number": "89643752416",
          "maskedNumber": "+8 (964) 375-24-16",
          "type": 1
        }
      ],
      "companies": [],
      "contacts": [],
      "customFieldData": [
        {
          "field": {
            "id": 10,
            "name": "String custom field",
            "type": 0,
            "objectType": 1
          },
          "value": "Test string"
        }
      ]
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

**Important:** **`files`**

`additionalEmailAddresses`, `address`, `birthDate`, `companies`, `contacts`, `createdDate`, `dateOfLastUpdate`, `description`, `email`, `facebook`, `files`, `gender`, `group`, `instagram`, `isCompany`, `isDeleted`, `lastname`, `midname`, `name`, `phones`, `position`, `site`, `skype`, `sourceDataVersion`, `sourceObjectId`, `supervisors`, `telegram`, `telegramId`, `template`, `vk`

---

### POST /contact/{id}

**Summary:** Update contact by number

**Description:** This method lets you update a contact or company by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`silent`** (query)
  - Silent mode


#### Request Body

Successful operation

**Examples:**

**example full name update:**

```json
{
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "name": "New Name",
  "midname": "New Midname",
  "lastname": "New Lastname"
}
```

**example birth date update from object:**

```json
{
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "birthDate": {
    "date": "01.12.1991"
  }
}
```

**example birth date update from string:**

```json
{
  "birthDate": "01.12.1991"
}
```

**example group update:**

```json
{
  "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
  "sourceDataVersion": "AADJIgAAAAA=",
  "group": {
    "id": 5
  }
}
```

**example contacts update:**

```json
{
  "contacts": [
    {
      "id": 5
    }
  ]
}
```

**example companies update:**

```json
{
  "companies": [
    {
      "id": 5
    }
  ]
}
```

**example supervisors update:**

```json
{
  "supervisors": {
    "users": [
      {
        "id": "user:22"
      }
    ],
    "groups": []
  }
}
```

**example email update:**

```json
{
  "email": "new-email-contact@mail.ru"
}
```

**example position update:**

```json
{
  "position": "sales manager"
}
```

**example mobile phone update:**

```json
{
  "phones": [
    {
      "number": "+19268545064",
      "type": 1
    }
  ]
}
```

**example work phone update:**

```json
{
  "phones": [
    {
      "number": "+192683550",
      "type": 2
    }
  ]
}
```

**example home phone update:**

```json
{
  "phones": [
    {
      "number": "+102683550",
      "type": 3
    }
  ]
}
```

**example other phone update:**

```json
{
  "phones": [
    {
      "number": "+2900113550",
      "type": 4
    }
  ]
}
```

**example update files:**

```json
{
  "files": [
    {
      "id": 10
    },
    {
      "id": 15
    }
  ]
}
```

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example field update from object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```

**example integrations data update:**

```json
{
  "telegramId": "0123456789",
  "telegram": "https://t.me/telegram_username",
  "facebook": "https://facebook.com/0123456789",
  "vk": "https://vk.com/id0123456789",
  "instagram": "https://www.instagram.com/instagram_username"
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "failures": {
    "field": "template",
    "error": "Field change failed"
  }
}
```


**202** - Accepted


**404** - Contact not found

**Example: example**

```json
{
  "result": "fail",
  "code": 2000,
  "error": "Contact for update not found by id 1"
}
```


**405** - Method Not Allowed

**Example: example**

```json
{
  "result": "fail",
  "code": 5,
  "error": "Scope denied, method not allowed"
}
```


---

### POST /contact/{id}/comments/

**Summary:** Add comment

**Description:** This method lets you add a new comment to a contact

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact


#### Request Body

**Examples:**

**Add new comment:**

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
  },
  "isPinned": true,
  "isHidden": false,
  "recipients": {
    "users": [
      {
        "id": "contact:10"
      }
    ],
    "groups": [
      {
        "id": 1
      }
    ]
  }
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 2001,
  "error": "Rest API error"
}
```


---

### POST /contact/{id}/comments/list

**Summary:** Get list of comments added to contact

**Description:** This method lets you get a list of comments added to a contact

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact


#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names, comma-delimited

  - **Available fields:** `id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, `dataTags`, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`
  - **Important:** To get data tags (analytics entries) attached to comments, include `dataTags` in the `fields` parameter

- **`typeList`** (string)

- **`resultOrder`** (array)


**Examples:**

**example:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,description,recipients",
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


#### Responses

**200** - Successful operation

**Example: Comments from contact by id 10**

```json
{
  "result": "success",
  "comments": [
    {
      "id": 1,
      "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
      "sourceDataVersion": "AADJIgAAAAA=",
      "dateTime": {
        "date": "05-04-2022",
        "time": "10:05",
        "datetime": "2022-04-05T10:05Z"
      },
      "type": "Comment",
      "fromType": "None",
      "description": "Hello",
      "contact": {
        "id": "contact:10"
      },
      "project": {
        "id": 3
      },
      "owner": {
        "id": "user:2",
        "name": "Ivan"
      },
      "isDeleted": false,
      "isPinned": false,
      "isHidden": false,
      "isNotRead": true,
      "recipients": {
        "users": [
          {
            "id": "contact:10",
            "name": "Alex"
          }
        ],
        "groups": []
      },
      "reminders": [],
      "dataTags": []
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

#### Available Fields

**Important:** **`dataTags`**, **`files`**, **`recipients`**

`id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, `dataTags`, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

---

### POST /contact/{id}/comments/{commentId}

**Summary:** Update comment

**Description:** This method lets you update a comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`commentId`** (path) **(required)**
  - Number of comment

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**Update exist comment, attach exist file:**

```json
{
  "description": "New text",
  "isPinned": true,
  "recipients": {
    "users": [
      {
        "id": "contact:10"
      }
    ],
    "groups": [
      {
        "id": 1
      }
    ]
  },
  "files": [
    {
      "id": 115234
    }
  ]
}
```


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```


---

### POST /contact/{id}/datatags/

**Summary:** Add a data tag entry with a new comment

**Description:** This method lets you add a data tag entry with a new comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact


#### Request Body

**Examples:**

**Add data tag entry as new comment with a custom field type Line:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value"
        }
      ]
    }
  ]
}
```

**Add two data tag entry as new comment with a custom field type Line:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value 1"
        }
      ]
    },
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value 2"
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Date and Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 6
          },
          "value": {
            "date": "11-10-2022"
          }
        },
        {
          "field": {
            "id": 7
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Date with time frame:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 65
          },
          "value": {
            "from": {
              "date": "21-12-2021",
              "time": "21:15"
            },
            "to": {
              "date": "22-12-2021",
              "time": "00:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 40
          },
          "value": {
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Date and time from string:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": "21-12-2021 12:15:00"
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Date and time from object:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": {
            "date": "21-12-2021",
            "time": "12:15"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 60
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type type Checkbox:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 70
          },
          "value": true
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Directory entry:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 2
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": "5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Directory entry, set empty value:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 0
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": ""
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Contact by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": "contact:5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Contact by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Employee by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": "user:3"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Employee by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": 3
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Counterparty by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": "contact:10"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Counterparty by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": 10
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Group, employee, or contact:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 130
          },
          "value": {
            "id": "group:1"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type List of users:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 140
          },
          "value": [
            {
              "id": "user:1"
            },
            {
              "id": "contact:7"
            },
            {
              "id": "group:5"
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Set of directory values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 150
          },
          "value": [
            {
              "id": 1
            },
            {
              "id": 2
            },
            {
              "id": 3
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Task:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 160
          },
          "value": {
            "id": 111
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Task set:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 170
          },
          "value": [
            {
              "id": 111
            },
            {
              "id": 112
            },
            {
              "id": 113
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Set of values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 200
          },
          "value": [
            "First element"
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Files:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 210
          },
          "value": [
            204308,
            205305
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Project:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 220
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Location:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 250
          },
          "value": {
            "address": "New York",
            "longitude": 40.71041692830323,
            "latitude": -74.00097407111207
          }
        }
      ]
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "keys": [
    11,
    12
  ],
  "commentId": 1523
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6001,
  "error": "Error add entry"
}
```


---

### POST /contact/{id}/datatags/{commentId}

**Summary:** Add a data tag entry to an existing comment

**Description:** This method lets you add a data tag entry to an existing comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`commentId`** (path) **(required)**
  - Number of comment


#### Request Body

**Examples:**

**Add data tag entry to an existing comment with a custom field type Number:**

```json
{
  "dataTag": {
    "id": 1
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 20
          },
          "value": 99
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 6
          },
          "value": {
            "date": "11-10-2022"
          }
        },
        {
          "field": {
            "id": 7
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date with time frame:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 65
          },
          "value": {
            "from": {
              "date": "21-12-2021",
              "time": "21:15"
            },
            "to": {
              "date": "22-12-2021",
              "time": "00:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 40
          },
          "value": {
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and time from string:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": "21-12-2021 12:15:00"
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and time from object:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": {
            "date": "21-12-2021",
            "time": "12:15"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 60
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type type Checkbox:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 70
          },
          "value": true
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Directory entry:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 2
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": "5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Directory entry, set empty value:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 0
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": ""
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Contact by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": "contact:5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Contact by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Employee by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": "user:3"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Employee by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": 3
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Counterparty by prefixedId':**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": "contact:10"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Counterparty by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": 10
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Group, employee, or contact:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 130
          },
          "value": {
            "id": "group:1"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type List of users:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 140
          },
          "value": [
            {
              "id": "user:1"
            },
            {
              "id": "contact:7"
            },
            {
              "id": "group:5"
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Set of directory values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 150
          },
          "value": [
            {
              "id": 1
            },
            {
              "id": 2
            },
            {
              "id": 3
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Task:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 160
          },
          "value": {
            "id": 111
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Task set:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 170
          },
          "value": [
            {
              "id": 111
            },
            {
              "id": 112
            },
            {
              "id": 113
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Set of values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 200
          },
          "value": [
            "First element"
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Files:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 210
          },
          "value": [
            204308,
            205305
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Project:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 220
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Location:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 250
          },
          "value": {
            "address": "New York",
            "longitude": 40.71041692830323,
            "latitude": -74.00097407111207
          }
        }
      ]
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "keys": [
    11,
    12
  ]
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6001,
  "error": "Error add entry"
}
```


---

## Custom fields

### GET /customfield/datatag/{id}

**Summary:** Get list of custom fields for data tag

**Description:** This method lets you get a list of custom fields for data tag

#### Parameters

- **`id`** (path) **(required)**
  - Data tag identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,type`
  - **Available fields:** `name`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "type": 0,
      "objectType": 4,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `objectType`, `type`

---

### GET /customfield/directory/{id}

**Summary:** Get list of custom fields for directory

**Description:** This method lets you get a list of custom fields for directory

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,type`
  - **Available fields:** `name`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "type": 0,
      "objectType": 2,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `objectType`, `type`

---

### GET /customfield/main

**Summary:** Get list of custom main fields

**Description:** This method lets you get a list of custom main fields

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, type, objectType, directoryId, directoryFields, enumValues, mainValue
  - Example: `id,name,group,type,objectType,directoryId,mainValue`
  - **Available fields:** `name`, `type`, `objectType`, `directoryId`, `directoryFields`, `enumValues`, `mainValue`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "type": 0,
      "objectType": 5,
      "mainValue": "Test string value"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `mainValue`, `name`, `objectType`, `type`

---

### GET /customfield/type

**Summary:** Get a list of a custom field types

**Description:** This method lets you get a list of custom field types

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customFieldTypes": [
    {
      "id": 0,
      "name": "Line"
    },
    {
      "id": 1,
      "name": "Number"
    },
    {
      "id": 2,
      "name": "Text"
    },
    {
      "id": 3,
      "name": "Date"
    },
    {
      "id": 4,
      "name": "Time"
    },
    {
      "id": 5,
      "name": "Date and time"
    },
    {
      "id": 6,
      "name": ""
    },
    {
      "id": 7,
      "name": "Checkbox"
    },
    {
      "id": 8,
      "name": "List"
    },
    {
      "id": 9,
      "name": "Directory entry"
    },
    {
      "id": 10,
      "name": "Contact"
    },
    {
      "id": 11,
      "name": "Employee"
    },
    {
      "id": 12,
      "name": "Counterparty"
    },
    {
      "id": 13,
      "name": "Group, employee, or contact"
    },
    {
      "id": 14,
      "name": "List of users"
    },
    {
      "id": 15,
      "name": "Set of directory values"
    },
    {
      "id": 16,
      "name": "Task"
    },
    {
      "id": 17,
      "name": "Task set"
    },
    {
      "id": 20,
      "name": "Set of values"
    },
    {
      "id": 21,
      "name": "Files"
    },
    {
      "id": 22,
      "name": "Project"
    },
    {
      "id": 23,
      "name": "Data tag summaries"
    },
    {
      "id": 24,
      "name": "Calculated field"
    },
    {
      "id": 25,
      "name": "Location"
    },
    {
      "id": 26,
      "name": "Subtask total"
    },
    {
      "id": 27,
      "name": "AI results field"
    },
    {
      "id": 28,
      "name": "Date with time frame"
    },
    {
      "id": 29,
      "name": "Totals field"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /customfield/main/

**Summary:** Create a custom main field

**Description:** This method lets you create a custom main field

#### Request Body

**Examples:**

**example of creating a main field with type Line:**

```json
{
  "name": "Main field - Line",
  "names": {
    "de": "Hauptfeld - Linie",
    "fr": "Champ principal - Ligne"
  },
  "type": 0,
  "mainValue": "Test string value"
}
```

**example of creating a main field with type Number:**

```json
{
  "name": "Main field - Number",
  "names": {
    "de": "Hauptfeld - Nummer",
    "fr": "Champ principal - Numéro"
  },
  "type": 1,
  "mainValue": 99
}
```

**example of creating a main field with type Text:**

```json
{
  "name": "Main field - Text",
  "names": {
    "de": "Hauptfeld - Text",
    "fr": "Champ principal - Texte"
  },
  "type": 2,
  "mainValue": "Test text value"
}
```

**example of creating a main field with type Date:**

```json
{
  "name": "Main field - Date",
  "names": {
    "de": "Hauptfeld - Datum",
    "fr": "Champ principal - Date"
  },
  "type": 3,
  "mainValue": {
    "date": "11-12-2024"
  }
}
```

**example of creating a main field with type Time:**

```json
{
  "name": "Main field - Time",
  "names": {
    "de": "Hauptfeld - Zeit",
    "fr": "Champ principal - Heure"
  },
  "type": 4,
  "mainValue": {
    "time": "17:55"
  }
}
```

**example of creating a main field of type Date and time from a string:**

```json
{
  "name": "Main field - Date and time",
  "names": {
    "de": "Hauptfeld - Datum und Uhrzeit",
    "fr": "Champ principal - Date et heure"
  },
  "type": 5,
  "mainValue": "21-12-2024 12:15:00"
}
```

**example of creating a main field of type Date and time from an object:**

```json
{
  "name": "Main field - Date and time",
  "names": {
    "de": "Hauptfeld - Datum und Uhrzeit",
    "fr": "Champ principal - Date et heure"
  },
  "type": 5,
  "mainValue": {
    "date": "21-12-2024",
    "time": "12:15"
  }
}
```

**example of creating a main field of type Period of time:**

```json
{
  "name": "Main field - Period of time",
  "names": {
    "de": "Hauptfeld - Zeitperiode",
    "fr": "Champ principal - Période de temps"
  },
  "type": 6,
  "mainValue": {
    "from": {
      "time": "01:15"
    },
    "to": {
      "time": "04:40"
    }
  }
}
```

**example of creating a main field of type Checkbox:**

```json
{
  "name": "Main field - Checkbox",
  "names": {
    "de": "Hauptfeld - Kontrollkästchen",
    "fr": "Champ principal - Case à cocher"
  },
  "type": 7,
  "mainValue": true
}
```

**example of creating a main field of type Directory entry:**

```json
{
  "name": "Main field - Directory entry",
  "names": {
    "de": "Hauptfeld - Verzeichniseintrag",
    "fr": "Champ principal - Entrée du répertoire"
  },
  "type": 9,
  "directoryId": 1,
  "mainValue": {
    "id": 2
  }
}
```

**example of creating a main field of type Contact by prefixedId:**

```json
{
  "name": "Main field - Contact",
  "names": {
    "de": "Hauptfeld - Kontakt",
    "fr": "Champ principal - Contact"
  },
  "type": 10,
  "mainValue": {
    "id": "contact:5"
  }
}
```

**example of creating a main field of type Contact by id:**

```json
{
  "name": "Main field - Contact",
  "names": {
    "de": "Hauptfeld - Kontakt",
    "fr": "Champ principal - Contact"
  },
  "type": 10,
  "mainValue": {
    "id": 5
  }
}
```

**example of creating a main field of type Employee by prefixedId:**

```json
{
  "name": "Main field - Employee",
  "names": {
    "de": "Hauptfeld - Mitarbeiter/in",
    "fr": "Champ principal - Employé"
  },
  "type": 11,
  "mainValue": {
    "id": "user:3"
  }
}
```

**example of creating a main field of type Employee by id:**

```json
{
  "name": "Main field - Employee",
  "names": {
    "de": "Hauptfeld - Mitarbeiter/in",
    "fr": "Champ principal - Employé"
  },
  "type": 11,
  "mainValue": {
    "id": 3
  }
}
```

**example of creating a main field of type Counterparty by prefixedId:**

```json
{
  "name": "Main field - Counterparty",
  "names": {
    "de": "Hauptfeld - Auftraggeber/in",
    "fr": "Champ principal - Contrepartie"
  },
  "type": 12,
  "mainValue": {
    "id": "contact:10"
  }
}
```

**example of creating a main field of type Counterparty by id:**

```json
{
  "name": "Main field - Counterparty",
  "names": {
    "de": "Hauptfeld - Auftraggeber/in",
    "fr": "Champ principal - Contrepartie"
  },
  "type": 12,
  "mainValue": {
    "id": 10
  }
}
```

**example of creating a main field of type Group, employee, or contact:**

```json
{
  "name": "Main field - Group, employee, or contact",
  "names": {
    "de": "Hauptfeld - Gruppe, Mitarbeiter/in oder Kontakt",
    "fr": "Champ principal - Groupe, employé ou contact"
  },
  "type": 13,
  "mainValue": {
    "id": "group:1"
  }
}
```

**example of creating a main field of type List of users:**

```json
{
  "name": "Main field - List of users",
  "names": {
    "de": "Hauptfeld - Liste der Benutzer",
    "fr": "Champ principal - Liste des utilisateurs"
  },
  "type": 14,
  "mainValue": [
    {
      "id": "user:1"
    },
    {
      "id": "contact:7"
    },
    {
      "id": "group:5"
    }
  ]
}
```

**example of creating a main field of type Set of directory values:**

```json
{
  "name": "Main field - Set of directory values",
  "names": {
    "de": "Hauptfeld - Set von Verzeichniswerten",
    "fr": "Champ principal - Ensemble de valeurs du répertoire"
  },
  "type": 15,
  "directoryId": 1,
  "mainValue": [
    {
      "id": 1
    },
    {
      "id": 2
    },
    {
      "id": 3
    }
  ]
}
```

**example of creating a main field of type Task:**

```json
{
  "name": "Main field - Task",
  "names": {
    "de": "Hauptfeld - Aufgabe",
    "fr": "Champ principal - Tâche"
  },
  "type": 16,
  "mainValue": {
    "id": 111
  }
}
```

**example of creating a main field of type Task set:**

```json
{
  "name": "Main field - Task set",
  "names": {
    "de": "Hauptfeld - Aufgabensatz",
    "fr": "Champ principal - Ensemble de tâches"
  },
  "type": 17,
  "mainValue": [
    {
      "id": 111
    },
    {
      "id": 112
    },
    {
      "id": 113
    }
  ]
}
```

**example of creating a main field of type Files:**

```json
{
  "name": "Main field - Files",
  "names": {
    "de": "Hauptfeld - Dateien",
    "fr": "Champ principal - Fichiers"
  },
  "type": 21,
  "mainValue": [
    204308,
    205305
  ]
}
```

**example of creating a main field of type Project:**

```json
{
  "name": "Main field - Project",
  "names": {
    "de": "Hauptfeld - Projekt",
    "fr": "Champ principal - Projet"
  },
  "type": 22,
  "mainValue": {
    "id": 5
  }
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

### POST /customfield/main/{id}

**Summary:** Update a custom main field

**Description:** This method lets you update a custom main field

#### Parameters

- **`id`** (path) **(required)**
  - Main field identifier


#### Request Body

**Examples:**

**example of update a main field name:**

```json
{
  "name": "Main field - New"
}
```

**example of update a main field names:**

```json
{
  "name": "Main field - New",
  "names": {
    "de": "Hauptfeld - Neu",
    "fr": "Champ principal - Nouvelle"
  }
}
```

**example of update a main field with type Line:**

```json
{
  "mainValue": "Test string value"
}
```

**example of update a main field with type Number:**

```json
{
  "mainValue": 99
}
```

**example of update a main field with type Text:**

```json
{
  "mainValue": "Test text value"
}
```

**example of update a main field with type Date:**

```json
{
  "mainValue": {
    "date": "11-12-2024"
  }
}
```

**example of update a main field with type Time:**

```json
{
  "mainValue": {
    "time": "17:55"
  }
}
```

**example of update a main field of type Date and time from a string:**

```json
{
  "mainValue": "21-12-2024 12:15:00"
}
```

**example of update a main field of type Date and time from an object:**

```json
{
  "mainValue": {
    "date": "21-12-2024",
    "time": "12:15"
  }
}
```

**example of update a main field of type Period of time:**

```json
{
  "mainValue": {
    "from": {
      "time": "01:15"
    },
    "to": {
      "time": "04:40"
    }
  }
}
```

**example of update a main field of type Checkbox:**

```json
{
  "mainValue": true
}
```

**example of update a main field of type Directory entry:**

```json
{
  "mainValue": {
    "id": 2
  }
}
```

**example of update a main field of type Contact by prefixedId:**

```json
{
  "mainValue": {
    "id": "contact:5"
  }
}
```

**example of update a main field of type Contact by id:**

```json
{
  "mainValue": {
    "id": 5
  }
}
```

**example of creating a main field of type Employee by prefixedId:**

```json
{
  "mainValue": {
    "id": "user:3"
  }
}
```

**example of update a main field of type Employee by id:**

```json
{
  "mainValue": {
    "id": 3
  }
}
```

**example of creating a main field of type Counterparty by prefixedId:**

```json
{
  "mainValue": {
    "id": "contact:10"
  }
}
```

**example of update a main field of type Counterparty by id:**

```json
{
  "mainValue": {
    "id": 10
  }
}
```

**example of update a main field of type Group, employee, or contact:**

```json
{
  "mainValue": {
    "id": "group:1"
  }
}
```

**example of update a main field of type List of users:**

```json
{
  "mainValue": [
    {
      "id": "user:1"
    },
    {
      "id": "contact:7"
    },
    {
      "id": "group:5"
    }
  ]
}
```

**example of update a main field of type Set of directory values:**

```json
{
  "mainValue": [
    {
      "id": 1
    },
    {
      "id": 2
    },
    {
      "id": 3
    }
  ]
}
```

**example of update a main field of type Task:**

```json
{
  "mainValue": {
    "id": 111
  }
}
```

**example of update a main field of type Task set:**

```json
{
  "mainValue": [
    {
      "id": 111
    },
    {
      "id": 112
    },
    {
      "id": 113
    }
  ]
}
```

**example of update a main field of type Files:**

```json
{
  "mainValue": [
    204308,
    205305
  ]
}
```

**example of update a main field of type Project:**

```json
{
  "mainValue": {
    "id": 5
  }
}
```


#### Responses

**200** - Ok

**Example: example**

```json
{
  "result": "success"
}
```


---

## Custom fields - Contact

### GET /customfield/contact

**Summary:** Get a list of a custom contact fields

**Description:** This method lets you get a list of custom contact and company fields

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 1,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### GET /customfield/contact/{id}

**Summary:** Get a list of a custom fields for contact

**Description:** This method lets you get a list of custom fields for contact or company

#### Parameters

- **`id`** (path) **(required)**
  - Number of contact

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 1,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### GET /customfield/group/contact

**Summary:** Get a list of a custom contact fields set

**Description:** This method lets you get a list of custom contact and company fields sets

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customFieldSets": [
    {
      "id": 10,
      "name": "My custom fields set for contacts"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /customfield/contact/

**Summary:** Create a custom field for contact

**Description:** This method lets you create a custom field for contact

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "Line",
  "names": {
    "en": "Line",
    "fr": "Ligne"
  },
  "type": 0,
  "groupId": 1
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

### POST /customfield/group/contact/

**Summary:** Create a custom fields set for contact

**Description:** This method lets you create a custom fields set for contact

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "My custom fields set for contacts"
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

## Custom fields - Employee

### GET /customfield/group/user

**Summary:** Get a list of a custom user fields set

**Description:** This method lets you get a list of custom user fields sets

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customFieldSets": [
    {
      "id": 10,
      "name": "My custom fields set for user"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### GET /customfield/user

**Summary:** Get list of custom employee fields

**Description:** This method lets you get a list of custom employee fields

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 6,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### GET /customfield/user/{id}

**Summary:** Get list of custom fields for employee

**Description:** This method lets you get a list of custom fields for employee

#### Parameters

- **`id`** (path) **(required)**
  - Number of employee
  - Example: `user:1 OR 1`

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 6,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### POST /customfield/group/user/

**Summary:** Create a custom fields set for user

**Description:** This method lets you create a custom fields set for user

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "My custom fields set for user"
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

### POST /customfield/user/

**Summary:** Create a custom field for user

**Description:** This method lets you create a custom field for user

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "Line",
  "names": {
    "en": "Line",
    "fr": "Ligne"
  },
  "type": 0,
  "groupId": 1
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

## Custom fields - Project

### GET /customfield/group/project

**Summary:** Get a list of a custom project fields set

**Description:** This method lets you get a list of custom project fields sets

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customFieldSets": [
    {
      "id": 10,
      "name": "My custom fields set for project"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### GET /customfield/project

**Summary:** Get a list of custom project fields

**Description:** This method lets you get a list of custom project fields

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 3,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### GET /customfield/project/{id}

**Summary:** Get list of custom fields for project

**Description:** This method lets you get a list of custom fields for project

#### Parameters

- **`id`** (path) **(required)**
  - Number of project

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,type,names`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 3,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### POST /customfield/group/project/

**Summary:** Create a custom fields set for project

**Description:** This method lets you create a custom fields set for project

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "My custom fields set for project"
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

### POST /customfield/project/

**Summary:** Create a custom field for project

**Description:** This method lets you create a custom field for project

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "Line",
  "names": {
    "en": "Line",
    "fr": "Ligne"
  },
  "type": 0,
  "groupId": 1
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

## Custom fields - Task

### GET /customfield/group/task

**Summary:** Get a list of a custom task fields set

**Description:** This method lets you get a list of custom task fields sets

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customFieldSets": [
    {
      "id": 10,
      "name": "My custom fields set for tasks"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### GET /customfield/task

**Summary:** Get list of custom task fields

**Description:** This method lets you get a list of custom task fields

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 0,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### GET /customfield/task/{id}

**Summary:** Get list of custom fields for task

**Description:** This method lets you get a list of custom fields for task

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, names, type, objectType, groupId, directoryId, directoryFields, enumValues
  - Example: `id,name,names,type`
  - **Available fields:** `name`, `names`, `type`, `objectType`, `groupId`, `directoryId`, `directoryFields`, `enumValues`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "customfields": [
    {
      "id": 10,
      "name": "Line",
      "names": {
        "en": "Line",
        "fr": "Ligne"
      },
      "type": 0,
      "objectType": 0,
      "groupId": 1
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`directoryFields`, `directoryId`, `enumValues`, `groupId`, `name`, `names`, `objectType`, `type`

---

### POST /customfield/group/task/

**Summary:** Create a custom fields set for task

**Description:** This method lets you create a custom fields set for task

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "My custom fields set for tasks"
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

### POST /customfield/task/

**Summary:** Create a custom field for task

**Description:** This method lets you create a custom field for task

#### Request Body

**Examples:**

**example:**

```json
{
  "name": "Line",
  "names": {
    "en": "Line",
    "fr": "Ligne"
  },
  "type": 0,
  "groupId": 1
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 123
}
```


---

## Data tags

### DELETE /datatag/entry/{key}

**Summary:** Delete data tag entry

**Description:** This method lets you delete a data tag entry by key

#### Parameters

- **`key`** (path) **(required)**
  - Key of the data tag entry


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "Access denied for data tag entry by key 13"
}
```


---

### GET /datatag/entry/{key}

**Summary:** Get data tag entry

**Description:** This method lets you get a data tag entry by key

#### Parameters

- **`key`** (path) **(required)**
  - Key of the data tag entry

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* dataTag, key, task, contact, commentId
  - Example: `key,dataTag,10,11`
  - **Available fields:** `key`, `task`, `contact`, `commentId`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "dataTag": {
    "id": 5,
    "name": "My data tag",
    "fields": [
      {
        "id": 10,
        "name": "Line field",
        "type": 10,
        "objectType": 4
      },
      {
        "id": 11,
        "name": "Date with time frame",
        "type": 28,
        "objectType": 4
      }
    ]
  },
  "key": 155,
  "commentId": 159756,
  "task": {
    "id": 1546,
    "name": "My task"
  },
  "customFieldData
  - **Important:** To get `customFieldData`, you must include field IDs in the `fields` parameter.
    For example: `fields=dataTag,key,customFieldData,3,4,5,16` where `3,4,5,16` are field IDs.
    Without field IDs, `customFieldData` will be empty even if `customFieldData` is in the fields list.
": [
    {
      "field": {
        "id": 10,
        "name": "Line field",
        "type": 10,
        "objectType": 4
      },
      "value": "String value"
    },
    {
      "field": {
        "id": 11,
        "name": "Date with time frame",
        "type": 28,
        "objectType": 4
      },
      "value": {
        "from": {
          "date": "21-12-2021",
          "time": "21:15",
          "datetime": "2021-12-21T21:15Z"
        },
        "to": {
          "date": "22-12-2021",
          "time": "00:40",
          "datetime": "2021-12-22T00:40Z"
        },
        "considerTimeZone": true,
        "stringValue": "21-12-2021 21:15 – 22-12-2021 00:40"
      }
    }
  ]
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6000,
  "error": "Entry not found by key - 155"
}
```


#### Available Fields

`commentId`, `contact`, `key`, `task`

---

### GET /datatag/{id}

**Summary:** Get data tag by identifier

**Description:** This method lets you get a data tag by its ID

#### Parameters

- **`id`** (path) **(required)**
  - Data tag identifier

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, group, fields
  - Example: `id,name,group,fields`
  - **Available fields:** `name`, `group`, `fields`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "dataTag": {
    "id": 1,
    "name": "My first data tag",
    "group": {
      "id": 1,
      "name": "First group"
    },
    "fields": [
      {
        "id": 10,
        "name": "String field",
        "type": 10,
        "objectType": 4
      }
    ]
  }
}
```


**404** - Not Found

**Example: example**

```json
{
  "result": "fail",
  "code": 6000,
  "error": "Data tag not found by id 13"
}
```


#### Available Fields

`fields`, `group`, `name`

---

### POST /datatag/entry/{key}

**Summary:** Update data tag entry

**Description:** This method lets you update a data tag entry

#### Parameters

- **`key`** (path) **(required)**
  - Key of the data tag entry

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "31-12-2022"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2023 12:15:00"
    }
  ]
}
```

**example field update from object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2023",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Date with time frame:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 65
      },
      "value": {
        "from": {
          "date": "21-12-2021",
          "time": "21:15"
        },
        "to": {
          "date": "22-12-2021",
          "time": "00:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6002,
  "error": "Update error"
}
```


---

### POST /datatag/list

**Summary:** Get data tags

**Description:** This method lets you get a list of data tags

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names separated by commas


**Examples:**

**example:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,group,fields"
}
```


#### Responses

**200** - Successful operation


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /datatag/{id}/entry/list

**Summary:** Get list of data tag entries

**Description:** This method lets you get a list of data tag entries

#### Parameters

- **`id`** (path) **(required)**
  - Identifier of data tag


#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names, comma-delimited
  - **Important:** To get `customFieldData`, you must include field IDs in the `fields` parameter.
    For example: `fields=dataTag,key,customFieldData,3,4,5,16` where `3,4,5,16` are field IDs.
    Without field IDs, `customFieldData` will be empty even if `customFieldData` is in the fields list.


- **`taskId`** (integer)
  - Number of task

- **`contactId`** (string)
  - Number of contact

- **`filters`** (array)


**Examples:**

**example:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,commentId,task,contact,10"
}
```

**example for a specific task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,10",
  "taskId": 5
}
```

**example for a specific contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,10",
  "contactId": "contact:12"
}
```

**example: filter by task template and start date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 12,
      "operator": "gt",
      "value": {
        "dateType": "otherDate",
        "dateValue": "01-06-2024"
      }
    },
    {
      "type": 51,
      "operator": "equal",
      "value": 200
    }
  ]
}
```

**example: filter by task project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 5,
      "operator": "equal",
      "value": 341
    }
  ]
}
```

**example: filter by task statuses:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 10,
      "operator": "equal",
      "value": [
        1,
        2
      ]
    }
  ]
}
```

**example: filter by task process and task counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 24,
      "operator": "equal",
      "value": 24948
    },
    {
      "type": 7,
      "operator": "equal",
      "value": 1713
    }
  ]
}
```

**example: filter by task object and task assigner:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 325,
      "operator": "equal",
      "value": [
        24954
      ]
    },
    {
      "type": 1,
      "operator": "equal",
      "value": "user:2"
    }
  ]
}
```

**example: filter by custom field Date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,5",
  "filters": [
    {
      "type": 3101,
      "field": 3,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-11-2022",
        "dateTo": "17-11-2022"
      }
    }
  ]
}
```

**example: filter by custom field Date and Period of time:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,28",
  "filters": [
    {
      "type": 3101,
      "field": 28,
      "operator": "equal",
      "value": {
        "dateType": "otherRange_withTime",
        "dateFrom": "15-11-2022 10:30",
        "dateTo": "15-11-2022 16:30"
      }
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,2273",
  "filters": [
    {
      "type": 3103,
      "field": 2273,
      "operator": "equal",
      "value": "user:46"
    }
  ]
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,2270",
  "filters": [
    {
      "type": 3104,
      "field": 2270,
      "operator": "equal",
      "value": "user:46"
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,5",
  "filters": [
    {
      "type": 3105,
      "field": 5,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,155",
  "filters": [
    {
      "type": 3106,
      "field": 155,
      "operator": "equal",
      "value": "contact:12"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,156",
  "filters": [
    {
      "type": 3116,
      "field": 156,
      "operator": "equal",
      "value": "contact:15"
    }
  ]
}
```

**example: filter by custom field Task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,9729",
  "filters": [
    {
      "type": 3117,
      "field": 9729,
      "operator": "equal",
      "value": 15
    }
  ]
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,9682",
  "filters": [
    {
      "type": 3108,
      "field": 9682,
      "operator": "equal",
      "value": "Test value"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,9676",
  "filters": [
    {
      "type": 3109,
      "field": 9676,
      "operator": "equal",
      "value": 535
    }
  ]
}
```

**example: filter by custom field Group, employee or contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,9655",
  "filters": [
    {
      "type": 3111,
      "field": 9655,
      "operator": "equal",
      "value": "group:5"
    }
  ]
}
```

**example: filter by custom field Checkbox:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,9708",
  "filters": [
    {
      "type": 3115,
      "field": 9708,
      "operator": "equal",
      "value": true
    }
  ]
}
```

**example: filter by custom field Date and Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "dataTag,key,3,2273",
  "filters": [
    {
      "type": 3101,
      "field": 3,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-11-2022",
        "dateTo": "17-11-2022"
      }
    },
    {
      "type": 3104,
      "field": 2273,
      "operator": "equal",
      "value": "user:46"
    }
  ]
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "string",
  "dataTagEntries": [
    {
      "dataTag": {
        "id": 0,
        "name": "string",
        "group": {
          "id": 0,
          "name": "string"
        },
        "fields": [
          {
            "id": 0,
            "name": "string",
            "type": 0,
            "objectType": 0,
            "groupId": 0,
            "directoryId": 0,
            "directoryFields": [
              0
            ],
            "enumValues": [
              "string"
            ]
          }
        ]
      },
      "key": 0,
      "commentId": 0,
      "task": {
        "id": 0,
        "name": "string"
      },
      "customFieldData": [
        {
          "field": {
            "id": 0,
            "name": "string",
            "type": 0,
            "objectType": 0,
            "groupId": 0,
            "directoryId": 0,
            "directoryFields": [
              0
            ],
            "enumValues": [
              "string"
            ]
          },
          "value": {}
        }
      ]
    }
  ]
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

## Directory

### DELETE /directory/{id}/entry/{key}

**Summary:** Delete directory entry

**Description:** This method lets you delete a directory entry by key

#### Parameters

- **`key`** (path) **(required)**
  - Key of the directory entry

- **`id`** (path) **(required)**
  - Directory identifier


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "Access denied for directory entry by key 10"
}
```


---

### GET /directory/groups

**Summary:** Get list of directory groups

**Description:** This method lets you get a list of directory groups

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "groups": [
    {
      "id": 1,
      "name": "My first directories group"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


#### Available Fields

`name`

---

### GET /directory/{id}

**Summary:** Get directory by identifier

**Description:** This method lets you get a directory from its ID

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, group, fields, sourceObjectId, sourceDataVersion
  - Example: `id,name,fields`
  - **Available fields:** `name`, `group`, `fields`, `sourceObjectId`, `sourceDataVersion`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "directory": {
    "id": 5,
    "name": "Products",
    "group": {
      "id": 1,
      "name": "Appliances"
    },
    "fields": [
      {
        "id": 1,
        "name": "Name",
        "type": 0,
        "objectType": 2
      }
    ]
  }
}
```


**404** - Not Found

**Example: example**

```json
{
  "result": "fail",
  "code": 8000,
  "error": "Directory not found by id -  13"
}
```


#### Available Fields

`fields`, `group`, `name`, `sourceDataVersion`, `sourceObjectId`

---

### GET /directory/{id}/entry/{key}

**Summary:** Get directory entry

**Description:** This method lets you geta directory entry by its key

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier

- **`key`** (path) **(required)**
  - Key of the directory entry

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* directory, key, parentKey, archived, isGroup
  - Example: `directory,parentKey,key,archived,isGroup,1296,1298`
  - **Available fields:** `key`, `parentKey`, `archived`, `isGroup`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "entry": {
    "directory": {
      "id": 175,
      "name": "Products"
    },
    "key": 12,
    "parentKey": 0,
    "archived": false,
    "isGroup": false,
    "customFieldData": [
      {
        "field": {
          "id": 1296,
          "name": "Name",
          "type": 0,
          "objectType": 2
        },
        "value": "Tomato",
        "stringValue": "Tomato"
      },
      {
        "field": {
          "id": 1298,
          "name": "Description",
          "type": 2,
          "objectType": 2
        },
        "value": "Test",
        "stringValue": "Test"
      }
    ]
  }
}
```


#### Available Fields

`archived`, `isGroup`, `key`, `parentKey`

---

### POST /directory/list

**Summary:** Get list of directories

**Description:** This method lets you get a list of directories

#### Request Body

**Properties:**

- **`groupId`** (number)

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited


**Examples:**

**example:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,group,fields"
}
```


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "directory": [
    {
      "id": 1,
      "name": "Milk products",
      "group": {
        "id": 1,
        "name": "Food"
      },
      "fields": [
        {
          "id": 0,
          "name": "Name",
          "type": 10,
          "objectType": 2
        }
      ]
    },
    {
      "id": 2,
      "name": "Auto parts",
      "group": {
        "id": 2,
        "name": "Auto"
      },
      "fields": [
        {
          "id": 10,
          "name": "Name",
          "type": 0,
          "objectType": 2
        }
      ]
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /directory/{id}/entry/

**Summary:** Add directory entry

**Description:** This method lets you add a directory entry

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier


#### Request Body

**Examples:**

**example add directory entry with custom field type Line:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test item name"
    }
  ]
}
```

**example add directory entry with custom field type Number:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 1
    }
  ]
}
```

**example add directory entry with custom field type Date:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "31-12-2023"
      }
    }
  ]
}
```

**example add directory entry with custom field type Time:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example add directory entry with custom field type Date and time from string:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example add directory entry with custom field type Date and time from object:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example add directory entry with custom field type Period of time:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example add directory entry with custom field type Checkbox:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example add directory entry with custom field type List:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example add directory entry with custom field type Directory entry:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example add directory entry with custom field type Directory entry, set empty value:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example add directory entry with custom field type Contact by prefixedId:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example add directory entry with custom field type Contact by id:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example add directory entry with custom field type Employee by prefixedId:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example add directory entry with custom field type Employee by id:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example add directory entry with custom field type Counterparty by prefixedId:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example add directory entry with custom field type Counterparty by id:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example add directory entry with custom field type Group, employee, or contact:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example add directory entry with custom field type List of users:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example add directory entry with custom field type Set of directory values:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example add directory entry with custom field type Task:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example add directory entry with custom field type Task set:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example add directory entry with custom field type Set of values:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example add directory entry with custom field type Files:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example add directory entry with custom field type Project:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example add directory entry with custom field type Location:**

```json
{
  "parentKey": 1,
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**201** - Created


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 8011,
  "error": "Error add entry"
}
```


---

### POST /directory/{id}/entry/list

**Summary:** Get list of directory entries

**Description:** This method lets you to get a list of directory entries

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier


#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names, comma-delimited
  - **Important:** To get `customFieldData` for directory entries, you must include field IDs in the `fields` parameter.
    For example: `fields=id,name,key,53,54` where `53,54` are custom field IDs.
    Without field IDs, `customFieldData` will be empty even if `customFieldData` is in the fields list.


- **`groupsOnly`** (boolean)

- **`entriesOnly`** (boolean)

- **`filterId`** (string)
  - Id for directory entries filter, get list by method '/directory/{id}/filters'

- **`filters`** (array)


**Examples:**

**example: filter by key:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 6006,
      "operator": "equal",
      "value": 5
    }
  ],
  "fields": "directory,parentKey,name,key"
}
```

**example: filter by some keys:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 6006,
      "operator": "equal",
      "value": [
        5,
        7
      ]
    }
  ],
  "fields": "directory,parentKey,name,key"
}
```

**example: getting only groups:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key",
  "groupsOnly": true
}
```

**example: getting only entries:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key",
  "entriesOnly": true
}
```

**example: filter by custom directory entries filter:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key",
  "filterId": 4115
}
```

**example: filter by custom field Date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,3",
  "filters": [
    {
      "type": 6103,
      "field": 3,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-12-2022",
        "dateTo": "17-12-2022"
      }
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,15",
  "filters": [
    {
      "type": 6113,
      "field": 15,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,10",
  "filters": [
    {
      "type": 6109,
      "field": 10,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,20",
  "filters": [
    {
      "type": 6107,
      "field": 20,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Set of directory values:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,21",
  "filters": [
    {
      "type": 6114,
      "field": 20,
      "operator": "equal",
      "value": "47;48;50"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,25",
  "filters": [
    {
      "type": 6108,
      "field": 25,
      "operator": "equal",
      "value": "contact:12"
    }
  ]
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,10",
  "filters": [
    {
      "type": 6101,
      "field": 10,
      "operator": "equal",
      "value": "Test value"
    }
  ]
}
```

**example: filter by custom field List:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,11",
  "filters": [
    {
      "type": 6106,
      "field": 11,
      "operator": "equal",
      "value": "Main"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,5",
  "filters": [
    {
      "type": 6102,
      "field": 5,
      "operator": "equal",
      "value": 999
    }
  ]
}
```

**example: filter by custom field Group, employee or contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,96",
  "filters": [
    {
      "type": 6112,
      "field": 96,
      "operator": "equal",
      "value": "group:5"
    }
  ]
}
```

**example: filter by custom field Checkbox:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,97",
  "filters": [
    {
      "type": 6105,
      "field": 97,
      "operator": "equal",
      "value": true
    }
  ]
}
```

**example: filter by custom field Task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,50",
  "filters": [
    {
      "type": 6115,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,50",
  "filters": [
    {
      "type": 6117,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,5",
  "filters": [
    {
      "type": 6110,
      "field": 5,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Date and Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,key,10",
  "filters": [
    {
      "type": 1,
      "field": 0,
      "operator": "equal",
      "value": null
    }
  ]
}
```

**example: filter archived entries:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "directory,parentKey,name,key,archived",
  "filters": [
    {
      "type": 6005,
      "operator": "equal",
      "value": true
    }
  ]
}
```


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "directoryEntries": [
    {
      "directory": {
        "id": 1,
        "name": "Products"
      },
      "key": 1,
      "parentKey": 0,
      "archived": false,
      "isGroup": false,
      "customFieldData": [
        {
          "field": {
            "id": 10,
            "name": "Name",
            "type": 0,
            "objectType": 2
          },
          "value": "Milk"
        }
      ]
    },
    {
      "directory": {
        "id": 1,
        "name": "Products"
      },
      "key": 2,
      "parentKey": 0,
      "name": "Products group 1"
    }
  ]
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /directory/{id}/entry/{key}

**Summary:** Update directory entry

**Description:** This method lets you update a directory entry

#### Parameters

- **`key`** (path) **(required)**
  - Key of the directory entry

- **`id`** (path) **(required)**
  - Directory identifier

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**example field update: archived:**

```json
{
  "archived": true
}
```

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "31-12-2022"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example field update from object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 8012,
  "error": "Entry update error"
}
```


---

### POST /directory/{id}/filters

**Summary:** Get list directory entries filters

**Description:** This method lets you get list directory entries filters

#### Parameters

- **`id`** (path) **(required)**
  - Directory identifier


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "filters": [
    {
      "id": "4115",
      "name": "My custom entries filter",
      "owner": {
        "id": "user:1",
        "name": "John"
      }
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

## Employee

### GET /user/groups

**Summary:** Get list of employee groups

**Description:** This method lets you get a list of employee groups

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "groups": [
    {
      "id": 1,
      "name": "My emploeey group"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


#### Available Fields

`name`

---

### GET /user/positions

**Summary:** Get list of employee positions

**Description:** This method lets you get a list of employee positions

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "posts": [
    {
      "id": 1,
      "name": "Product manager"
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`name`

---

### GET /user/{id}

**Summary:** Get employee by number

**Description:** This method lets you get an employee by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of employee

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, midname, lastname, gender, isDeleted, birthDate, groups, role, login, email, secondaryEmails, telegramId, telegram, status, phones, customFieldData, languageCode, position, sourceObjectId, sourceDataVersion
  - Example: `id,name,description,10`
  - **Available fields:** `name`, `midname`, `lastname`, `gender`, `isDeleted`, `birthDate`, `groups`, `role`, `login`, `email`, `secondaryEmails`, `telegramId`, `telegram`, `status`, `phones`, `customFieldData`, `languageCode`, `position`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (query)
  - Unique identifier of external application


#### Responses

**200** - OK

**Example: example for fields: name,midname,lastname,10 (id employee custom field type Line)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "name": "Ivan",
    "midname": "Ivanovich",
    "lastname": "Ivanov",
    "customFieldData": [
      {
        "field": {
          "id": 10,
          "name": "My test line field",
          "type": 0,
          "objectType": 6
        },
        "value": "Test value"
      }
    ]
  }
}
```

**Example: example for fields: name,birthDate,20 (id employee custom field type Number)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "name": "Ivan",
    "birthDate": {
      "date": "01-12-1995",
      "time": "00:00",
      "datetime": "1995-12-01T00:00Z"
    },
    "customFieldData": [
      {
        "field": {
          "id": 20,
          "name": "My test number field",
          "type": 1,
          "objectType": 6
        },
        "value": 99
      }
    ]
  }
}
```

**Example: example for fields: 30 (id employee custom field type Date)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 30,
          "name": "My test date field",
          "type": 3,
          "objectType": 6
        },
        "value": {
          "date": "11-11-2021",
          "time": "00:00",
          "datetime": "2021-11-11T00:00Z"
        }
      }
    ]
  }
}
```

**Example: example for field: 40 (id employee custom field type Time)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 40,
          "name": "My test time field",
          "type": 4,
          "objectType": 6
        },
        "value": {
          "time": "17:50"
        }
      }
    ]
  }
}
```

**Example: example for field: 50 (id employee custom field type Date and time)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 50,
          "name": "My test date and time field",
          "type": 5,
          "objectType": 6
        },
        "value": {
          "date": "21-12-2021",
          "time": "12:15"
        }
      }
    ]
  }
}
```

**Example: example for field: 60 (id employee custom field type Period of time)**

```json
{
  "result": "success",
  "couserntact": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 60,
          "name": "My test time period field",
          "type": 6,
          "objectType": 6
        },
        "value": {
          "from": {
            "time": "01:15"
          },
          "to": {
            "time": "04:40"
          }
        }
      }
    ]
  }
}
```

**Example: example for field: 70 (id employee custom field type Checkbox)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 70,
          "name": "My test checkbox field",
          "type": 7,
          "objectType": 6
        },
        "value": true
      }
    ]
  }
}
```

**Example: example for field: 80 (id employee custom field type List)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 80,
          "name": "My test enum field",
          "type": 8,
          "objectType": 6
        },
        "value": "Enum value"
      }
    ]
  }
}
```

**Example: example for field: 90 (id employee custom field type Directory entry)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 90,
          "name": "My test directory entry field",
          "type": 9,
          "objectType": 6,
          "directoryId": 10
        },
        "value": {
          "id": 2,
          "value": "Item value"
        }
      }
    ]
  }
}
```

**Example: example for field: 100 (id employee custom field type Contact)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 100,
          "name": "My test counterparty field",
          "type": 10,
          "objectType": 6
        },
        "value": {
          "id": "contact:5",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 110 (id employee custom field type Employee)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 110,
          "name": "My test employee field",
          "type": 11,
          "objectType": 3
        },
        "value": {
          "id": "user:3",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 120 (id employee custom field type Counterparty)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 120,
          "name": "My test counterparty field",
          "type": 12,
          "objectType": 6
        },
        "value": {
          "id": "contact:10",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 130 (id employee custom field type Group, employee, or contact)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 130,
          "name": "My test group, employee, or contact field",
          "type": 13,
          "objectType": 6
        },
        "value": {
          "id": "user:1",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 140 (id employee custom field type List of users)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 140,
          "name": "My test list of users field",
          "type": 14,
          "objectType": 6
        },
        "value": [
          {
            "id": "user:1",
            "name": "Petrov Petr"
          },
          {
            "id": "contact:7",
            "name": "Ivanov Ivan"
          },
          {
            "id": "group:5",
            "name": "Work group"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 150 (id employee custom field type Set of directory values)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 150,
          "name": "My test set of directory values field",
          "type": 15,
          "objectType": 6,
          "directoryId": 10
        },
        "value": [
          {
            "id": 1,
            "value": "Item value one"
          },
          {
            "id": 2,
            "value": "Item value two"
          },
          {
            "id": 3,
            "value": "Item value three"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 160 (id employee custom field type Task)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 160,
          "name": "My test task field",
          "type": 16,
          "objectType": 6
        },
        "value": {
          "id": 111,
          "name": "My task"
        }
      }
    ]
  }
}
```

**Example: example for field: 170 (id employee custom field type Task set)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 170,
          "name": "My test task set field",
          "type": 17,
          "objectType": 6
        },
        "value": [
          {
            "id": 111,
            "name": "My task 1"
          },
          {
            "id": 112,
            "name": "My task 2"
          },
          {
            "id": 113,
            "name": "My task 3"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 200 (id employee custom field type Set of values)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 200,
          "name": "My test set of values field",
          "type": 20,
          "objectType": 6
        },
        "value": [
          "First element",
          "Two element",
          "Three element"
        ]
      }
    ]
  }
}
```

**Example: example for field: 210 (id employee custom field type Files)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 210,
          "name": "My test files field",
          "type": 21,
          "objectType": 6
        },
        "value": [
          204308,
          205305
        ]
      }
    ]
  }
}
```

**Example: example for field: 220 (id employee custom field type Project)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 220,
          "name": "My test project field",
          "type": 22,
          "objectType": 6
        },
        "value": {
          "id": 5,
          "name": "My project"
        }
      }
    ]
  }
}
```

**Example: example for field: 230 (id employee custom field type Data tag summaries)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 230,
          "name": "My test data tag summaries field",
          "type": 23,
          "objectType": 6
        },
        "value": {
          "id": 1.2
        }
      }
    ]
  }
}
```

**Example: example for field: 240 (id employee custom field type Calculated field)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 240,
          "name": "My test calculated field",
          "type": 24,
          "objectType": 6
        },
        "value": {
          "id": "Formula result"
        }
      }
    ]
  }
}
```

**Example: example for field: 250 (id employee custom field type Location)**

```json
{
  "result": "success",
  "user": {
    "id": 1,
    "customFieldData": [
      {
        "field": {
          "id": 250,
          "name": "My test location field",
          "type": 25,
          "objectType": 6
        },
        "value": {
          "address": "New York",
          "longitude": 40.71041692830323,
          "latitude": -74.00097407111207
        }
      }
    ]
  }
}
```


**400** - Bad Request

**Example: example-1**

```json
{
  "result": "fail",
  "code": 4000,
  "error": "Employee for update not found by id - 1"
}
```


#### Available Fields

**Important:** **`customFieldData`**

`birthDate`, `customFieldData`, `email`, `gender`, `groups`, `isDeleted`, `languageCode`, `lastname`, `login`, `midname`, `name`, `phones`, `position`, `role`, `secondaryEmails`, `sourceDataVersion`, `sourceObjectId`, `status`, `telegram`, `telegramId`

---

### POST /user/

**Summary:** Create employee

**Description:** This method lets you create a new employee

#### Request Body

**Examples:**

**create employee:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "gender": "Male",
  "languageCode": "En",
  "birthDate": {
    "date": "01-12-2000",
    "time": "00:00",
    "datetime": "2000-12-01T00:00Z"
  },
  "groups": [
    {
      "id": 1
    }
  ],
  "role": "User",
  "login": "test",
  "password": "testpass",
  "email": "test@test.com",
  "secondaryEmails": [],
  "status": "Active",
  "phones": [
    {
      "number": "Test phone",
      "maskedNumber": "+123456789",
      "type": 0
    }
  ],
  "position": {
    "id": 23,
    "name": "manager"
  }
}
```

**example create employee with set field: custom field type Line:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test string"
    }
  ]
}
```

**example create employee with set field: custom field type Number:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example create employee with set field: custom field type Date:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example create employee with set field: custom field type Time:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example create employee with set field from string: custom field type Date and time:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example create employee with set field from object: custom field type Date and time:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example create employee with set field: custom field type Period of time:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example create employee with set field: custom field type Checkbox:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example create employee with set field: custom field type List:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example create employee with set field: custom field type Directory entry:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    }
  ]
}
```

**example create employee with set field: custom field type Contact by prefixedId:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example create employee with set field: custom field type Contact by id:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create employee with set field: custom field type Employee by prefixedId:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example create employee with set field: custom field type Employee by id:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example create employee with set field: custom field type Counterparty by prefixedId:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example create employee with set field: custom field type Counterparty by id:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example create employee with set field: custom field type Group, employee, or contact:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example create employee with set field: custom field type List of users:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example create employee with set field: custom field type Set of directory values:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example create employee with set field: custom field type Task:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example create employee with set field: custom field type Task set:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example create contact with set field: custom field type Set of values:**

```json
{
  "templateId": 1,
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example create employee with set field: custom field type Files:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example create employee with set field: custom field type Project:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create employee with set field: custom field type Location:**

```json
{
  "name": "Ivan",
  "midname": "Ivanovich",
  "lastname": "Ivanov",
  "email": "test@test.com",
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 24,
  "error": "Billing limit - user not created - {\"name\": \"Ivan\", \"midname\": \"Ivanovich\", \"lastname\": \"Ivanov\"}"
}
```


---

### POST /user/list

**Summary:** Get list of employees

**Description:** This method lets you get a list of employees

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`onlyActive`** (boolean)
  - Flag for retrieving only active employees

- **`prefixedId`** (boolean)
  - Flag for retrieving id with a prefix

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited

- **`sourceId`** (string)
  - Unique identifier of external application

- **`filters`** (array)


**Examples:**

**example: without filter:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname"
}
```

**example: to get an id with a prefix:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "prefixedId": true,
  "fields": "id"
}
```

**example: filter by group:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,group",
  "filters": [
    {
      "type": 9001,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by phone:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,phones",
  "filters": [
    {
      "type": 9002,
      "operator": "equal",
      "value": "+1052456789"
    }
  ]
}
```

**example: filter by extension number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,extensionNumber",
  "filters": [
    {
      "type": 9004,
      "operator": "equal",
      "value": "456789"
    }
  ]
}
```

**example: filter by external email:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,email",
  "filters": [
    {
      "type": 9003,
      "operator": "equal",
      "value": "test@email.com"
    }
  ]
}
```

**example: filter by birth date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,birthDate",
  "filters": [
    {
      "type": 9120,
      "operator": "equal",
      "value": {
        "dateType": "otherDate",
        "dateValue": "01-12-2002"
      }
    }
  ]
}
```

**example: filter by position name as string:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,position",
  "filters": [
    {
      "type": 9005,
      "operator": "equal",
      "value": "manager"
    }
  ]
}
```

**example: filter by position name as object:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,position",
  "filters": [
    {
      "type": 9005,
      "operator": "equal",
      "value": {
        "name": "manager"
      }
    }
  ]
}
```

**example: filter by position id as number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,position",
  "filters": [
    {
      "type": 9127,
      "operator": "equal",
      "value": 23
    }
  ]
}
```

**example: filter by position id as object:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,position",
  "filters": [
    {
      "type": 9127,
      "operator": "equal",
      "value": {
        "id": 23
      }
    }
  ]
}
```

**example: filter by part of name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 9006,
      "operator": "equal",
      "value": "Ivanov Ivan Ivanovich"
    }
  ]
}
```

**example: filter by first name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 9121,
      "operator": "equal",
      "value": "Ivan"
    }
  ]
}
```

**example: filter by middle name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 9122,
      "operator": "equal",
      "value": "Ivanovich"
    }
  ]
}
```

**example: filter by last name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 9123,
      "operator": "equal",
      "value": "Ivanov"
    }
  ]
}
```

**example: filter by telegramId:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,telegramId",
  "filters": [
    {
      "type": 9126,
      "operator": "equal",
      "value": 123456
    }
  ]
}
```

**example: filter by language code:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,languagecode",
  "filters": [
    {
      "type": 9124,
      "operator": "equal",
      "value": "En"
    }
  ]
}
```

**example: filter by number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname",
  "filters": [
    {
      "type": 9008,
      "operator": "equal",
      "value": 5
    }
  ]
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,87",
  "filters": [
    {
      "type": 9101,
      "operator": "equal",
      "value": "Test string value",
      "field": 87
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,15",
  "filters": [
    {
      "type": 9113,
      "field": 15,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,10",
  "filters": [
    {
      "type": 9109,
      "field": 10,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,20",
  "filters": [
    {
      "type": 9107,
      "field": 20,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Set of directory values:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,21",
  "filters": [
    {
      "type": 9114,
      "field": 21,
      "operator": "equal",
      "value": "47;48;50"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,25",
  "filters": [
    {
      "type": 9108,
      "field": 25,
      "operator": "equal",
      "value": "contact:12"
    }
  ]
}
```

**example: filter by custom field List:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,11",
  "filters": [
    {
      "type": 9106,
      "field": 11,
      "operator": "equal",
      "value": "Main"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,5",
  "filters": [
    {
      "type": 9102,
      "field": 5,
      "operator": "equal",
      "value": 999
    }
  ]
}
```

**example: filter by custom field Group, employee or contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,96",
  "filters": [
    {
      "type": 9112,
      "field": 96,
      "operator": "equal",
      "value": "group:5"
    }
  ]
}
```

**example: filter by custom field Checkbox:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,97",
  "filters": [
    {
      "type": 9105,
      "field": 97,
      "operator": "equal",
      "value": true
    }
  ]
}
```

**example: filter by custom field Task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,50",
  "filters": [
    {
      "type": 9115,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,50",
  "filters": [
    {
      "type": 9117,
      "field": 50,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,5",
  "filters": [
    {
      "type": 9110,
      "field": 5,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Date and Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,midname,lastname,3,5",
  "filters": [
    {
      "type": 9103,
      "field": 3,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-12-2022",
        "dateTo": "17-12-2022"
      }
    },
    {
      "type": 9109,
      "field": 5,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "users": [
    {
      "id": 1,
      "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
      "sourceDataVersion": "AADJIgAAAAA=",
      "name": "Ivan",
      "midname": "Ivanovich",
      "lastname": "Ivanov",
      "gender": "Male",
      "birthDate": {
        "date": "01-12-2000",
        "time": "00:00",
        "datetime": "2000-12-01T00:00Z"
      },
      "groups": [
        {
          "id": 1,
          "name": "Managers"
        }
      ],
      "role": "User",
      "login": "ivan",
      "email": "ivan@example.com",
      "secondaryEmails": [],
      "status": "Active",
      "phones": [
        {
          "number": "+123456789",
          "maskedNumber": "Mobile phone",
          "type": 1
        }
      ],
      "customFieldData": []
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error"
}
```


---

### POST /user/{id}

**Summary:** Update employee by number

**Description:** This method lets you update an employee by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of employee

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**example update: name, groups, role and email:**

```json
{
  "name": "Ivan",
  "groups": [
    {
      "id": 2
    }
  ],
  "role": "User",
  "email": "new@example.com"
}
```

**example update: gender, birthDate:**

```json
{
  "gender": "Male",
  "birthDate": {
    "date": "01-12-2000",
    "time": "00:00",
    "datetime": "2000-12-01T00:00Z"
  }
}
```

**example update language:**

```json
{
  "languageCode": "En"
}
```

**example update position by id:**

```json
{
  "position": {
    "id": 23
  }
}
```

**example update position by name:**

```json
{
  "position": {
    "name": "manager"
  }
}
```

**example update position set empty:**

```json
{
  "position": {
    "id": 0
  }
}
```

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example field update from object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "failures": {
    "field": "position",
    "error": "Position not found by name - manager"
  }
}
```


**404** - Employee not found

**Example: example**

```json
{
  "result": "fail",
  "code": 4000,
  "error": "Employee not found by id - 1"
}
```


**405** - Method Not Allowed

**Example: example**

```json
{
  "result": "fail",
  "code": 5,
  "error": "Scope denied, method not allowed"
}
```


---

## File

### DELETE /file/{id}

**Summary:** Delete file

**Description:** This method lets you delete a file by its ID

#### Parameters

- **`id`** (path) **(required)**
  - File identifier


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "file",
  "code": 7000,
  "error": "File not found by id 13"
}
```


---

### GET /file/{id}

**Summary:** Get file by identifier

**Description:** This method lets you get a file by its ID

#### Parameters

- **`id`** (path) **(required)**
  - File identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, size, downloadUrl
  - Example: `name,size`
  - **Available fields:** `name`, `size`, `downloadUrl`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "file": {
    "id": 10,
    "size": 1024,
    "name": "My file"
  }
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 7000,
  "error": "File not found by id 13"
}
```


#### Available Fields

`downloadUrl`, `name`, `size`

---

### GET /file/{id}/download

**Summary:** Download file

**Description:** This method lets you download file

#### Parameters

- **`id`** (path) **(required)**
  - File identifier


#### Responses

**302** - Redirects to a download location


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 7000,
  "error": "File not found by id"
}
```


---

### POST /file/

**Summary:** Upload file

**Description:** This method lets you upload file to Planfix

#### Parameters

- **`targetType`** (query)
  - Defines the type of entity the uploaded file is associated with.


#### Request Body

**Properties:**

- **`file`** (string) (required)
  - File for upload


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "id": 124
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 7001,
  "error": "Rest API error upload file my file"
}
```


---

### POST /file/from-url/

**Summary:** Upload file by link

**Description:** This method lets you upload a file to Planfix using a link

#### Parameters

- **`targetType`** (query)
  - Defines the type of entity the uploaded file is associated with.


#### Request Body

**Examples:**

**example:**

```json
{
  "name": "My upload file",
  "url": "https://cloud.my/69582925112467.jpg"
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "id": 147
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 7002,
  "error": "Rest API error"
}
```


---

### POST /file/{id}

**Summary:** Update file

**Description:** This method lets you update a file name

#### Parameters

- **`id`** (path) **(required)**
  - File identifier


#### Request Body

**Properties:**

- **`name`** (string)


**Examples:**

**example of update a file name:**

```json
{
  "name": "Main file - New"
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "file",
  "code": 6,
  "error": "Access denied for file by id - 13"
}
```


---

### POST /file/{id}/attach/contact

**Summary:** Attach file to contact

**Description:** This method lets you attach file to target contact

#### Parameters

- **`id`** (path) **(required)**
  - File identifier

- **`id`** (query) **(required)**
  - Number of contact


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "Access denied for contact by id - 20"
}
```


---

### POST /file/{id}/attach/project

**Summary:** Attach file to project

**Description:** This method lets you attach file to target project

#### Parameters

- **`id`** (path) **(required)**
  - File identifier

- **`id`** (query) **(required)**
  - Number of project


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "Access denied for project by id - 5"
}
```


---

### POST /file/{id}/attach/task

**Summary:** Attach file to task

**Description:** This method lets you attach file to target task

#### Parameters

- **`id`** (path) **(required)**
  - File identifier

- **`id`** (query) **(required)**
  - Number of task


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "Access denied for task by id - 10"
}
```


---

## Monitoring

### GET /ping

**Summary:** Checks the availability of the REST service

**Description:** Checks the availability of the REST service

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success"
}
```


**401** - Unauthorized

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

## Object

### GET /object/{id}

**Summary:** Get object by number

**Description:** This method lets you get a object by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of object


#### Responses

**200** - successful operation


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### GET /object/{id}/statuses

**Summary:** Get list of task statuses for object

**Description:** This method lets you get a list of task statuses for object

#### Parameters

- **`id`** (path) **(required)**
  - Number of object

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, color, isActive, hasDeadline, isAppliedIndividually, texts
  - Example: `name,isActive,texts`
  - **Available fields:** `name`, `color`, `isActive`, `hasDeadline`, `isAppliedIndividually`, `texts`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "statuses": [
    {
      "id": 1,
      "name": "New",
      "color": "#4573b1",
      "isActive": true,
      "hasDeadline": true,
      "isAppliedIndividually": false,
      "texts": [
        {
          "lang": "Ru",
          "name": "Новая"
        },
        {
          "lang": "En",
          "name": "New"
        }
      ]
    }
  ]
}
```


#### Available Fields

`color`, `hasDeadline`, `isActive`, `isAppliedIndividually`, `name`, `texts`

---

### POST /object/list

**Summary:** Get list of objects

**Description:** This method lets you get a list of objects

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list


**Examples:**

**example::**

```json
{
  "offset": 0,
  "pageSize": 100
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "objects": [
    {
      "id": 1,
      "name": "My object"
    }
  ]
}
```


---

## Process

### GET /process/contact

**Summary:** Get list of contact processes

**Description:** This method lets you get a list of contact processes

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "processes": [
    {
      "id": 1,
      "name": "My contact process"
    }
  ]
}
```


#### Available Fields

`name`

---

### GET /process/task

**Summary:** Get list of task processes

**Description:** This method lets you get a list of task processes

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "processes": [
    {
      "id": 1,
      "name": "My task process"
    }
  ]
}
```


#### Available Fields

`name`

---

### GET /process/task/{id}/statuses

**Summary:** Get list of task statuses for process

**Description:** This method lets you get a list of task statuses for process

#### Parameters

- **`id`** (path) **(required)**
  - Process identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, color, isActive, hasDeadline, isAppliedIndividually, texts
  - Example: `name,isActive,texts`
  - **Available fields:** `name`, `color`, `isActive`, `hasDeadline`, `isAppliedIndividually`, `texts`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "statuses": [
    {
      "id": 1,
      "name": "New",
      "color": "#4573b1",
      "isActive": true,
      "hasDeadline": true,
      "isAppliedIndividually": false,
      "texts": [
        {
          "lang": "Ru",
          "name": "Новая"
        },
        {
          "lang": "En",
          "name": "New"
        }
      ]
    }
  ]
}
```


#### Available Fields

`color`, `hasDeadline`, `isActive`, `isAppliedIndividually`, `name`, `texts`

---

## Project

### GET /project/groups

**Summary:** Get list of project groups

**Description:** This method lets you get a list of project groups

#### Parameters

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name
  - Example: `id,name`
  - **Available fields:** `name`


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "groups": [
    {
      "id": 1,
      "name": "My project group"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


#### Available Fields

`name`

---

### GET /project/templates

**Summary:** Get list of project templates

**Description:** This method lets you get a list of all project templates

#### Parameters

- **`offset`** (query)
  - Offset from beginning of list

- **`pageSize`** (query)
  - Size of requested list

- **`sourceId`** (query)
  - Unique identifier of external application

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, description, status, owner, parent, template, group, counterparty, startDate, endDate, hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, participants, auditors, clientManagers, isDeleted, sourceObjectId, sourceDataVersion
  - **Available fields:** `name`, `description`, `status`, `owner`, `parent`, `template`, `group`, `counterparty`, `startDate`, `endDate`, `hiddenForEmployees`, `hiddenForClients`, `overdue`, `isCloseToDeadline`, `hasEndDate`, `assignees`, `participants`, `auditors`, `clientManagers`, `isDeleted`, `sourceObjectId`, `sourceDataVersion`


#### Responses

**200** - successful operation


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`assignees`, `auditors`, `clientManagers`, `counterparty`, `description`, `endDate`, `group`, `hasEndDate`, `hiddenForClients`, `hiddenForEmployees`, `isCloseToDeadline`, `isDeleted`, `name`, `overdue`, `owner`, `parent`, `participants`, `sourceDataVersion`, `sourceObjectId`, `startDate`, `status`, `template`

---

### GET /project/{id}

**Summary:** Get project by number

**Description:** This method lets you get a project by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of project

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, description, status, owner, parent, template, group, counterparty, startDate, endDate, hiddenForEmployees, hiddenForClients, overdue, isCloseToDeadline, hasEndDate, assignees, participants, auditors, clientManagers, isDeleted, sourceObjectId, sourceDataVersion
  - Example: `id,name,description,10`
  - **Available fields:** `name`, `description`, `status`, `owner`, `parent`, `template`, `group`, `counterparty`, `startDate`, `endDate`, `hiddenForEmployees`, `hiddenForClients`, `overdue`, `isCloseToDeadline`, `hasEndDate`, `assignees`, `participants`, `auditors`, `clientManagers`, `isDeleted`, `sourceObjectId`, `sourceDataVersion`

- **``** ()


#### Responses

**200** - successful operation

**Example: example**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
    "sourceDataVersion": "AADJIgAAAAA=",
    "name": "My project",
    "description": "Test",
    "status": {
      "id": 1
    },
    "owner": {
      "id": "user:5",
      "name": "Mark"
    },
    "parent": {
      "id": 1
    },
    "template": {
      "id": 2
    },
    "group": {
      "id": 1,
      "name": "Project group"
    },
    "counterparty": {
      "id": "contact:2",
      "name": "Djon"
    },
    "startDate": {
      "date": "01-12-2022",
      "time": "00:00",
      "datetime": "2022-12-01T00:00Z"
    },
    "endDate": {
      "date": "01-12-2023",
      "time": "00:00",
      "datetime": "2023-12-01T00:00Z"
    },
    "hiddenForEmployees": true,
    "hiddenForClients": true,
    "overdue": true,
    "isCloseToDeadline": true,
    "hasEndDate": true,
    "assignees": {
      "users": [
        {
          "id": "user:5",
          "name": "Alex"
        }
      ],
      "groups": [
        {
          "id": 1,
          "name": "Developers"
        }
      ]
    },
    "participants": {
      "users": [
        {
          "id": "user:5",
          "name": "Alex"
        }
      ],
      "groups": [
        {
          "id": 1,
          "name": "Developers"
        }
      ]
    },
    "auditors": {
      "users": [
        {
          "id": "user:5",
          "name": "Alex"
        }
      ],
      "groups": [
        {
          "id": 1,
          "name": "Developers"
        }
      ]
    },
    "clientManagers": {
      "users": [
        {
          "id": "user:5",
          "name": "Alex"
        }
      ]
    },
    "isDeleted": false,
    "customFieldData": [
      {
        "field": {
          "id": 1,
          "name": "Line",
          "type": 0,
          "objectType": 3,
          "groupId": 0
        },
        "value": "Test string value"
      }
    ]
  }
}
```

**Example: example for fields: name,description,10 (id project custom field type Line)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "name": "Project name",
    "description": "Project description",
    "customFieldData": [
      {
        "field": {
          "id": 10,
          "name": "My test string field",
          "type": 0,
          "objectType": 3
        },
        "value": "Test value"
      }
    ]
  }
}
```

**Example: example for fields: name,startDate,20 (id project custom field type Number)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "name": "Project name",
    "startDate": {
      "date": "01-12-2022",
      "time": "00:00",
      "datetime": "2022-12-01T00:00Z"
    },
    "customFieldData": [
      {
        "field": {
          "id": 20,
          "name": "My test number field",
          "type": 1,
          "objectType": 3
        },
        "value": 99
      }
    ]
  }
}
```

**Example: example for field: 30 (id project custom field type Date)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 30,
          "name": "My test date field",
          "type": 3,
          "objectType": 3
        },
        "value": {
          "date": "11-11-2021",
          "time": "00:00",
          "datetime": "2021-11-11T00:00Z"
        }
      }
    ]
  }
}
```

**Example: example for field: 40 (id project custom field type Time)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 40,
          "name": "My test time field",
          "type": 4,
          "objectType": 3
        },
        "value": {
          "time": "17:50"
        }
      }
    ]
  }
}
```

**Example: example for field: 50 (id project custom field type Date and time)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 50,
          "name": "Date and time",
          "type": 5,
          "objectType": 3,
          "groupId": 9
        },
        "value": {
          "datetime": "2023-05-31T03:10Z",
          "date": "31-05-2023",
          "time": "03:10"
        },
        "stringValue": "31-05-2023 03:10"
      }
    ]
  }
}
```

**Example: example for field: 60 (id project custom field type Period of time)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 60,
          "name": "My test time period field",
          "type": 6,
          "objectType": 3
        },
        "value": {
          "from": {
            "time": "01:15"
          },
          "to": {
            "time": "04:40"
          }
        }
      }
    ]
  }
}
```

**Example: example for field: 70 (id project custom field type Checkbox)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 70,
          "name": "My test checkbox field",
          "type": 7,
          "objectType": 3
        },
        "value": true
      }
    ]
  }
}
```

**Example: example for field: 80 (id project custom field type List)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 80,
          "name": "My test enum field",
          "type": 8,
          "objectType": 3
        },
        "value": "Enum value"
      }
    ]
  }
}
```

**Example: example for field: 90 (id project custom field type Directory entry)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 90,
          "name": "My test directory entry field",
          "type": 9,
          "objectType": 3,
          "directoryId": 10
        },
        "value": {
          "id": 2,
          "value": "Item value"
        }
      }
    ]
  }
}
```

**Example: example for field: 100 (id project custom field type Contact)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 100,
          "name": "My test counterparty field",
          "type": 10,
          "objectType": 3
        },
        "value": {
          "id": "contact:5",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 110 (id project custom field type Employee)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 110,
          "name": "My test employee field",
          "type": 11,
          "objectType": 3
        },
        "value": {
          "id": "user:3",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 120 (id project custom field type Counterparty)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 120,
          "name": "My test counterparty field",
          "type": 12,
          "objectType": 1
        },
        "value": {
          "id": "contact:10",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 130 (id project custom field type Group, employee, or contact)**

```json
{
  "result": "success",
  "project": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 130,
          "name": "My test group, employee, or contact field",
          "type": 13,
          "objectType": 3
        },
        "value": {
          "id": "user:1",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 140 (id project custom field type List of users)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 140,
          "name": "My test list of users field",
          "type": 14,
          "objectType": 3
        },
        "value": [
          {
            "id": "user:1",
            "name": "Petrov Petr"
          },
          {
            "id": "contact:7",
            "name": "Ivanov Ivan"
          },
          {
            "id": "group:5",
            "name": "Work group"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 150 (id project custom field type Set of directory values)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 150,
          "name": "My test set of directory values field",
          "type": 15,
          "objectType": 3,
          "directoryId": 10
        },
        "value": [
          {
            "id": 1,
            "value": "Item value one"
          },
          {
            "id": 2,
            "value": "Item value two"
          },
          {
            "id": 3,
            "value": "Item value three"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 160 (id project custom field type Task)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 160,
          "name": "My test task field",
          "type": 16,
          "objectType": 3
        },
        "value": {
          "id": 111,
          "name": "My task"
        }
      }
    ]
  }
}
```

**Example: example for field: 170 (id project custom field type Task set)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 170,
          "name": "My test task set field",
          "type": 17,
          "objectType": 3
        },
        "value": [
          {
            "id": 111,
            "name": "My task 1"
          },
          {
            "id": 112,
            "name": "My task 2"
          },
          {
            "id": 113,
            "name": "My task 3"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 200 (id project custom field type Set of values)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 200,
          "name": "My test set of values field",
          "type": 20,
          "objectType": 3
        },
        "value": [
          "First element",
          "Two element",
          "Three element"
        ]
      }
    ]
  }
}
```

**Example: example for field: 210 (id project custom field type Files)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 210,
          "name": "My test files field",
          "type": 21,
          "objectType": 3
        },
        "value": [
          204308,
          205305
        ]
      }
    ]
  }
}
```

**Example: example for field: 220 (id project custom field type Project)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 220,
          "name": "My test project field",
          "type": 22,
          "objectType": 3
        },
        "value": {
          "id": 5,
          "name": "My project"
        }
      }
    ]
  }
}
```

**Example: example for field: 230 (id project custom field type Data tag summaries)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 230,
          "name": "My test data tag summaries field",
          "type": 23,
          "objectType": 3
        },
        "value": {
          "id": 1.2
        }
      }
    ]
  }
}
```

**Example: example for field: 240 (id project custom field type Calculated field)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 240,
          "name": "My test calculated field",
          "type": 24,
          "objectType": 3
        },
        "value": {
          "id": "Formula result"
        }
      }
    ]
  }
}
```

**Example: example for field: 250 (id project custom field type Location)**

```json
{
  "result": "success",
  "project": {
    "id": 5,
    "customFieldData": [
      {
        "field": {
          "id": 250,
          "name": "My test location field",
          "type": 25,
          "objectType": 3
        },
        "value": {
          "address": "New York",
          "longitude": 40.71041692830323,
          "latitude": -74.00097407111207
        }
      }
    ]
  }
}
```


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

`assignees`, `auditors`, `clientManagers`, `counterparty`, `description`, `endDate`, `group`, `hasEndDate`, `hiddenForClients`, `hiddenForEmployees`, `isCloseToDeadline`, `isDeleted`, `name`, `overdue`, `owner`, `parent`, `participants`, `sourceDataVersion`, `sourceObjectId`, `startDate`, `status`, `template`

---

### GET /project/{id}/files

**Summary:** Get project files

**Description:** This method lets you get project files

#### Parameters

- **`id`** (path) **(required)**
  - Number of project

- **`pageSize`** (query)
  - Size of requested list

- **`offset`** (query)
  - Offset from beginning of list


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "files": [
    {
      "id": 10,
      "size": 1024,
      "name": "My first file"
    },
    {
      "id": 20,
      "size": 2048,
      "name": "My second file"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


---

### POST /project/

**Summary:** Create project

**Description:** This method lets you create a new project

#### Request Body

**Examples:**

**example create project:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "status": {
    "id": 1
  },
  "owner": {
    "id": "user:1"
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
    "users": [
      {
        "id": "user:3"
      }
    ],
    "groups": [
      {
        "id": 4
      }
    ]
  },
  "participants": {
    "users": [
      {
        "id": "contact:5"
      },
      {
        "id": "user:5"
      }
    ]
  },
  "clientManagers": {
    "users": [
      {
        "id": "user:1"
      }
    ]
  },
  "customFieldData": []
}
```

**example create project, set assigner and assignees:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "assigner": {
    "id": "user:1"
  },
  "assignees": {
    "users": [
      {
        "id": "user:5"
      },
      {
        "id": "contact:1"
      }
    ],
    "groups": [
      {
        "id": 3
      }
    ]
  }
}
```

**example create project, set counterparty:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "counterparty": {
    "id": 5
  }
}
```

**example create project, set status:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "status": {
    "id": 8
  }
}
```

**example create project, set parent:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "parent": {
    "id": 1
  }
}
```

**example create project, set group:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "group": {
    "id": 4
  }
}
```

**example create project, set overdue:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "overdue": true
}
```

**example create project, set dates from object:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "startDateTime": {
    "date": "01-01-2023"
  },
  "endDateTime": {
    "date": "01-02-2023"
  }
}
```

**example create project, set dates from string:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "startDateTime": "01-01-2023",
  "endDateTime": "01-02-2023"
}
```

**example create project, set files:**

```json
{
  "name": "My new project",
  "description": "Project description",
  "files": [
    {
      "id": 10
    },
    {
      "id": 15
    }
  ]
}
```

**example create project with set field: custom field type Line:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test string"
    }
  ]
}
```

**example create project with set field: custom field type Number:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example create project with set field: custom field type Date:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example create project with set field: custom field type Time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example create project with set field from string: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2023 12:15:00"
    }
  ]
}
```

**example create project with set field from object: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "21-12-2023",
        "time": "12:15"
      }
    }
  ]
}
```

**example create project with set field: custom field type Period of time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example create project with set field: custom field type Checkbox:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example create project with set field: custom field type List:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example create project with set field: custom field type Directory entry:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    }
  ]
}
```

**example create project with set field: custom field type Contact by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example create project with set field: custom field type Contact by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create project with set field: custom field type Employee by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example create project with set field: custom field type Employee by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example create project with set field: custom field type Counterparty by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example create project with set field: custom field type Counterparty by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example create project with set field: custom field type Group, employee, or contact:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example create project with set field: custom field type List of users:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example create project with set field: custom field type Set of directory entry:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example create project with set field: custom field type Task:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example create project with set field: custom field type Task set:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example create project with set field: custom field type Set of values:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example create project with set field: custom field type Files:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example create project with set field: custom field type Project:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create project with set field: custom field type Location:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New project name",
  "description": "Project description",
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 3001,
  "error": "Rest API error"
}
```


---

### POST /project/list

**Summary:** Get list of projects

**Description:** This method lets you get a list of projects

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited

- **`sourceId`** (string)
  - Unique identifier of external application

- **`filters`** (array)


**Examples:**

**example: filter by name:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5001,
      "operator": "equal",
      "value": "My project"
    }
  ],
  "fields": "id,name,description"
}
```

**example: filter by group:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5002,
      "operator": "equal",
      "value": 1666
    }
  ],
  "fields": "id,name,group"
}
```

**example: filter by start date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5013,
      "operator": "equal",
      "value": {
        "dateType": "otherDate",
        "dateValue": "23-03-2022"
      }
    }
  ],
  "fields": "id,name,description,startDate",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**example: filter by end date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5005,
      "operator": "equal",
      "value": {
        "dateType": "yesterday"
      }
    }
  ],
  "fields": "id,name,description,endDate"
}
```

**example: filter by owner:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5004,
      "operator": "equal",
      "value": "user:1"
    }
  ],
  "fields": "id,name,description,owner"
}
```

**example: filter by assignees:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5011,
      "operator": "equal",
      "value": "contact:5"
    }
  ],
  "fields": "id,name,description,assignees"
}
```

**example: filter by auditors:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5012,
      "operator": "equal",
      "value": "group:1"
    }
  ],
  "fields": "id,name,description,auditors"
}
```

**example: filter by counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5003,
      "operator": "equal",
      "value": 3
    }
  ],
  "fields": "id,name,description,counterparty"
}
```

**example: filter by status:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5006,
      "operator": "equal",
      "value": 2
    }
  ],
  "fields": "id,name,description,status"
}
```

**example: filter by number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5007,
      "operator": "equal",
      "value": 15
    }
  ],
  "fields": "id,name,description"
}
```

**example: filter by some numbers:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5007,
      "operator": "equal",
      "value": [
        15,
        17
      ]
    }
  ],
  "fields": "id,name,description"
}
```

**example: filter by client manager:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5008,
      "operator": "equal",
      "value": "user:3"
    }
  ],
  "fields": "id,name,clientManagers"
}
```

**example: filter by template:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5010,
      "operator": "equal",
      "value": 1510
    }
  ],
  "fields": "id,name,template"
}
```

**example: filter by parent project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5014,
      "operator": "equal",
      "value": 1496
    }
  ],
  "fields": "id,name,parent"
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5109,
      "operator": "equal",
      "value": "user:3",
      "field": 35
    }
  ],
  "fields": "id,name,description,35"
}
```

**example: filter by custom field Date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,36",
  "filters": [
    {
      "type": 5103,
      "field": 36,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-11-2022",
        "dateTo": "17-11-2022"
      }
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,37",
  "filters": [
    {
      "type": 5113,
      "field": 37,
      "operator": "equal",
      "value": "user:46"
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,38",
  "filters": [
    {
      "type": 5107,
      "field": 38,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,139",
  "filters": [
    {
      "type": 5110,
      "field": 39,
      "operator": "equal",
      "value": "contact:12"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,40",
  "filters": [
    {
      "type": 5108,
      "field": 40,
      "operator": "equal",
      "value": "contact:15"
    }
  ]
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,41",
  "filters": [
    {
      "type": 5101,
      "field": 41,
      "operator": "equal",
      "value": "Test value"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,42",
  "filters": [
    {
      "type": 5102,
      "field": 42,
      "operator": "equal",
      "value": 535
    }
  ]
}
```

**example: filter by custom field Data and custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,36,35",
  "filters": [
    {
      "type": 5103,
      "field": 36,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-11-2022",
        "dateTo": "17-11-2022"
      }
    },
    {
      "type": 5109,
      "operator": "equal",
      "value": "user:3",
      "field": 35
    }
  ]
}
```


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "string",
  "projects": [
    {
      "result": "success",
      "project": {
        "id": 5,
        "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
        "sourceDataVersion": "AADJIgAAAAA=",
        "name": "My project",
        "description": "Test",
        "status": {
          "id": 1
        },
        "owner": {
          "id": "user:5",
          "name": "Mark"
        },
        "parent": {
          "id": 1
        },
        "template": {
          "id": 2
        },
        "group": {
          "id": 1,
          "name": "Project group"
        },
        "counterparty": {
          "id": "contact:2",
          "name": "Djon"
        },
        "startDate": {
          "date": "01-12-2022",
          "time": "00:00",
          "datetime": "2022-12-01T00:00Z"
        },
        "endDate": {
          "date": "01-12-2023",
          "time": "00:00",
          "datetime": "2023-12-01T00:00Z"
        },
        "hiddenForEmployees": true,
        "hiddenForClients": true,
        "overdue": true,
        "isCloseToDeadline": true,
        "hasEndDate": true,
        "assignees": {
          "users": [
            {
              "id": "user:5",
              "name": "Alex"
            }
          ],
          "groups": [
            {
              "id": 1,
              "name": "Developers"
            }
          ]
        },
        "participants": {
          "users": [
            {
              "id": "user:5",
              "name": "Alex"
            }
          ],
          "groups": [
            {
              "id": 1,
              "name": "Developers"
            }
          ]
        },
        "auditors": {
          "users": [
            {
              "id": "user:5",
              "name": "Alex"
            }
          ],
          "groups": [
            {
              "id": 1,
              "name": "Developers"
            }
          ]
        },
        "clientManagers": {
          "users": [
            {
              "id": "user:5",
              "name": "Alex"
            }
          ]
        },
        "isDeleted": false,
        "customFieldData": [
          {
            "field": {
              "id": 1,
              "name": "Line",
              "type": 0,
              "objectType": 3,
              "groupId": 0
            },
            "value": "Test string value"
          }
        ]
      }
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error"
}
```


---

### POST /project/{id}

**Summary:** Update project by number

**Description:** This method lets you update the project data by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of project

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**example name update:**

```json
{
  "name": "New project name"
}
```

**example description update:**

```json
{
  "name": "New project description"
}
```

**example status update:**

```json
{
  "status": {
    "id": 6
  }
}
```

**example owner and assignees update:**

```json
{
  "owner": {
    "id": "user:1"
  },
  "assignees": {
    "users": [
      {
        "id": "user:5"
      },
      {
        "id": "contact:1"
      }
    ],
    "groups": [
      {
        "id": 3
      }
    ]
  }
}
```

**example update counterparty:**

```json
{
  "counterparty": {
    "id": 5
  }
}
```

**example end date update from object:**

```json
{
  "endDate": {
    "date": "01-02-2023"
  }
}
```

**example end date update from string:**

```json
{
  "endDate": "01-02-2023"
}
```

**example end date update set empty value:**

```json
{
  "hasEndDate": false
}
```

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example field update frpm object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "12-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "failures": {
    "field": "name",
    "error": "Field change failed"
  }
}
```


**404** - Project not found

**Example: example**

```json
{
  "result": "fail",
  "code": 3000,
  "error": "Project for update not found by id 1"
}
```


**405** - Method Not Allowed

**Example: example**

```json
{
  "result": "fail",
  "code": 5,
  "error": "Scope denied, method not allowed"
}
```


---

## Report

### GET /report/status/{requestId}

**Summary:** Check report status and get saved report by request identifier

**Description:** This method allows you to check the status of a report generation request. If the report is completed, it also returns the saved report data.

#### Parameters

- **`requestId`** (path) **(required)**
  - Request identifier


#### Responses

**200** - OK

**Example: example ready**

```json
{
  "result": "success",
  "status": "ready",
  "save": {
    "id": 3,
    "name": "Generated report save",
    "reportId": 1
  }
}
```

**Example: example in progress**

```json
{
  "result": "success",
  "status": "in_progress"
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 9003,
  "error": "Request id does not exist"
}
```


---

### GET /report/{id}

**Summary:** Get report by identifier

**Description:** This method lets you get a report by its ID

#### Parameters

- **`id`** (path) **(required)**
  - Report identifier

- **`fields`** (query)
  - Fields returned - system field names, comma-delimited.  *Possible for system fields:* id, name, fields
  - Example: `id,name,fields`
  - **Available fields:** `name`, `fields`


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "report": {
    "id": 3,
    "name": "My report",
    "fields": [
      {
        "id": 1,
        "num": 1,
        "formula": "",
        "name": "Quantity",
        "hidden": false
      },
      {
        "id": 4,
        "num": 2,
        "formula": "",
        "name": "Cost",
        "hidden": false
      },
      {
        "id": 3,
        "num": 2,
        "formula": "Quantity*Cost",
        "name": "Amount",
        "hidden": false
      }
    ]
  }
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 9000,
  "error": "Report not found by id 3"
}
```


#### Available Fields

`fields`, `name`

---

### POST /report/list

**Summary:** Get list of reports

**Description:** This method lets you get a list of reports

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited


**Examples:**

**example::**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name"
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "reports": [
    {
      "id": 1,
      "name": "My report"
    }
  ]
}
```


---

### POST /report/{id}/generate

**Summary:** Generate report

**Description:** This method lets you generate a report

#### Parameters

- **`id`** (path) **(required)**
  - Report identifier


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "requestId": "F558lgNHoNkkkG7BCKaQNk0C49SXHaTc"
}
```


**403** - Forbidden

**Example: example billing error**

```json
{
  "result": "fail",
  "code": 9001,
  "error": "Report billing error"
}
```

**Example: example rate limit error**

```json
{
  "result": "fail",
  "code": 9002,
  "error": "Report already in progress by requestId - F558lgNHoNkkkG7BCKaQNk0C49SXHaTc"
}
```


---

### POST /report/{id}/save/list

**Summary:** Get list of saved reports

**Description:** This method lets you get a list of saved reports

#### Parameters

- **`id`** (path) **(required)**
  - Report identifier


#### Request Body

**Properties:**

- **`fields`** (string)
  - Fields returned - system field names, comma-delimited


**Examples:**

**example::**

```json
{
  "fields": "id,reportId,dateTime,name,chunks,chunksCount"
}
```


#### Responses

**200** - OK

**Example: Example**

```json
{
  "result": "success",
  "saves": [
    {
      "id": 1,
      "reportId": 1,
      "dateTime": {
        "date": "01-12-2023 (dd-MM-yyyy)",
        "time": "00:00 (HH:mm)",
        "datetime": "2023-12-01T00:00Z (yyyy-MM-dd'T'HH:mm'Z')"
      },
      "name": "Save first for my report",
      "chunks": 4,
      "chunksCount": 5
    }
  ]
}
```


---

### POST /report/{id}/save/{saveId}/data

**Summary:** Get data from saved report

**Description:** This method lets you get data from a saved report

#### Parameters

- **`id`** (path) **(required)**
  - Report identifier

- **`saveId`** (path) **(required)**
  - Saved report identifier

- **`chunk`** (query)
  - Index of chunk from saved report data


#### Responses

**200** - OK

**Example: Example 1**

```json
{
  "chunk": 0,
  "rows": [
    {
      "type": "Header",
      "depth": 0,
      "items": [
        {
          "text": "Quantity",
          "link": "",
          "hidden": false
        },
        {
          "text": "Cost",
          "link": "",
          "hidden": false
        },
        {
          "text": "Amount",
          "link": "",
          "hidden": false
        }
      ]
    },
    {
      "type": "Normal",
      "depth": 0,
      "items": [
        {
          "text": 2,
          "link": "",
          "hidden": false
        },
        {
          "text": 750,
          "link": "",
          "hidden": false
        },
        {
          "text": 1500,
          "link": "",
          "hidden": false
        }
      ]
    }
  ]
}
```


---

## Task

### GET /task/recurring

**Summary:** Get a list of recurring tasks

**Description:** This method allows you to get a list of recurring tasks.

#### Parameters

- **`offset`** (query)
  - Offset from beginning of list

- **`pageSize`** (query)
  - Size of requested list

- **`sourceId`** (query)
  - Unique identifier of external application

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, sourceObjectId, sourceDataVersion
  - **Available fields:** `name`, `description`, `priority`, `status`, `processId`, `resultChecking`, `type`, `assigner`, `parent`, `object`, `template`, `project`, `counterparty`, `dateTime`, `startDateTime`, `endDateTime`, `hasStartDate`, `hasEndDate`, `hasStartTime`, `hasEndTime`, `delayedTillDate`, `dateOfLastUpdate`, `duration`, `durationUnit`, `durationType`, `overdue`, `closeToDeadLine`, `notAcceptedInTime`, `inFavorites`, `isSummary`, `isSequential`, `assignees`, `participants`, `auditors`, `recurrence`, `isDeleted`, `files`, `sourceObjectId`, `sourceDataVersion`


#### Responses

**200** - successful operation


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

**Important:** **`files`**

`assignees`, `assigner`, `auditors`, `closeToDeadLine`, `counterparty`, `dateOfLastUpdate`, `dateTime`, `delayedTillDate`, `description`, `duration`, `durationType`, `durationUnit`, `endDateTime`, `files`, `hasEndDate`, `hasEndTime`, `hasStartDate`, `hasStartTime`, `inFavorites`, `isDeleted`, `isSequential`, `isSummary`, `name`, `notAcceptedInTime`, `object`, `overdue`, `parent`, `participants`, `priority`, `processId`, `project`, `recurrence`, `resultChecking`, `sourceDataVersion`, `sourceObjectId`, `startDateTime`, `status`, `template`, `type`

---

### GET /task/templates

**Summary:** Get list of task templates

**Description:** This method lets you get a list of all task templates

#### Parameters

- **`offset`** (query)
  - Offset from beginning of list

- **`pageSize`** (query)
  - Size of requested list

- **`sourceId`** (query)
  - Unique identifier of external application

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, sourceObjectId, sourceDataVersion
  - **Available fields:** `name`, `description`, `priority`, `status`, `processId`, `resultChecking`, `type`, `assigner`, `parent`, `object`, `template`, `project`, `counterparty`, `dateTime`, `startDateTime`, `endDateTime`, `hasStartDate`, `hasEndDate`, `hasStartTime`, `hasEndTime`, `delayedTillDate`, `dateOfLastUpdate`, `duration`, `durationUnit`, `durationType`, `overdue`, `closeToDeadLine`, `notAcceptedInTime`, `inFavorites`, `isSummary`, `isSequential`, `assignees`, `participants`, `auditors`, `recurrence`, `isDeleted`, `files`, `sourceObjectId`, `sourceDataVersion`


#### Responses

**200** - successful operation


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

**Important:** **`files`**

`assignees`, `assigner`, `auditors`, `closeToDeadLine`, `counterparty`, `dateOfLastUpdate`, `dateTime`, `delayedTillDate`, `description`, `duration`, `durationType`, `durationUnit`, `endDateTime`, `files`, `hasEndDate`, `hasEndTime`, `hasStartDate`, `hasStartTime`, `inFavorites`, `isDeleted`, `isSequential`, `isSummary`, `name`, `notAcceptedInTime`, `object`, `overdue`, `parent`, `participants`, `priority`, `processId`, `project`, `recurrence`, `resultChecking`, `sourceDataVersion`, `sourceObjectId`, `startDateTime`, `status`, `template`, `type`

---

### GET /task/{id}

**Summary:** Get task by number

**Description:** This method lets you get a task by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`fields`** (query)
  - Fields returned - custom field identifiers, system field names, comma-delimited.  *Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, actualCompletionDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, dataTags, sourceObjectId, sourceDataVersion
  - Example: `id,name,description,101,115`
  - **Available fields:** `name`, `description`, `priority`, `status`, `processId`, `resultChecking`, `type`, `assigner`, `parent`, `object`, `template`, `project`, `counterparty`, `dateTime`, `startDateTime`, `endDateTime`, `hasStartDate`, `hasEndDate`, `hasStartTime`, `hasEndTime`, `delayedTillDate`, `actualCompletionDate`, `dateOfLastUpdate`, `duration`, `durationUnit`, `durationType`, `overdue`, `closeToDeadLine`, `notAcceptedInTime`, `inFavorites`, `isSummary`, `isSequential`, `assignees`, `participants`, `auditors`, `recurrence`, `isDeleted`, `files`, `dataTags`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (query)
  - Unique identifier of external application


#### Responses

**200** - successful operation

**Example: example for field: name**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "name": "Task name"
  }
}
```

**Example: example for field: files**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "files": [
      {
        "id": 10,
        "size": 1024,
        "name": "My first file"
      },
      {
        "id": 20,
        "size": 2048,
        "name": "My second file"
      }
    ]
  }
}
```

**Example: example for field: dataTags**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "dataTags": [
      {
        "dataTag": {
          "id": 10,
          "name": "My first data tag"
        },
        "key": 1
      },
      {
        "dataTag": {
          "id": 20,
          "name": "My second data tag"
        },
        "key": 1
      }
    ]
  }
}
```

**Example: example for fields: name,description,10 (id task custom field type Line)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "name": "Task name",
    "description": "Task description",
    "customFieldData": [
      {
        "field": {
          "id": 10,
          "name": "My test string field",
          "type": 0,
          "objectType": 1
        },
        "value": "Test value"
      }
    ]
  }
}
```

**Example: example for fields: name,startDateTime,20 (id task custom field type Number)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "name": "Task name",
    "startDateTime": {
      "date": "01-12-2022",
      "time": "00:00",
      "datetime": "2022-12-01T00:00Z"
    },
    "customFieldData": [
      {
        "field": {
          "id": 20,
          "name": "My test number field",
          "type": 1,
          "objectType": 1
        },
        "value": 99
      }
    ]
  }
}
```

**Example: example for field: 30 (id task custom field type Date)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 30,
          "name": "My test date field",
          "type": 3,
          "objectType": 1
        },
        "value": {
          "date": "11-11-2021",
          "time": "00:00",
          "datetime": "2021-11-11T00:00Z"
        }
      }
    ]
  }
}
```

**Example: example for field: 40 (id task custom field type Time)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 40,
          "name": "My test time field",
          "type": 4,
          "objectType": 1
        },
        "value": {
          "time": "17:50"
        }
      }
    ]
  }
}
```

**Example: example for field: 50 (id task custom field type Date and time)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 50,
          "name": "My test date and time field",
          "type": 5,
          "objectType": 0
        },
        "value": {
          "date": "21-12-2021",
          "time": "12:15"
        }
      }
    ]
  }
}
```

**Example: example for field: 60 (id task custom field type Period of time)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 60,
          "name": "My test time period field",
          "type": 6,
          "objectType": 1
        },
        "value": {
          "from": {
            "time": "01:15"
          },
          "to": {
            "time": "04:40"
          }
        }
      }
    ]
  }
}
```

**Example: example for field: 70 (id task custom field type Checkbox)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 70,
          "name": "My test checkbox field",
          "type": 7,
          "objectType": 1
        },
        "value": true
      }
    ]
  }
}
```

**Example: example for field: 80 (id task custom field type List)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 80,
          "name": "My test enum field",
          "type": 8,
          "objectType": 1
        },
        "value": "Enum value"
      }
    ]
  }
}
```

**Example: example for field: 90 (id task custom field type Directory entry)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 90,
          "name": "My test directory entry field",
          "type": 9,
          "objectType": 1,
          "directoryId": 10
        },
        "value": {
          "id": 2,
          "value": "Item value"
        }
      }
    ]
  }
}
```

**Example: example for field: 100 (id task custom field type Contact)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 100,
          "name": "My test counterparty field",
          "type": 10,
          "objectType": 1
        },
        "value": {
          "id": "contact:5",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 110 (id task custom field type Employee)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 110,
          "name": "My test employee field",
          "type": 11,
          "objectType": 1
        },
        "value": {
          "id": "user:3",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 120 (id task custom field type Counterparty)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 120,
          "name": "My test counterparty field",
          "type": 12,
          "objectType": 1
        },
        "value": {
          "id": "contact:10",
          "name": "Ivanov Ivan"
        }
      }
    ]
  }
}
```

**Example: example for field: 130 (id task custom field type Group, employee, or contact)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 130,
          "name": "My test group, employee, or contact field",
          "type": 13,
          "objectType": 1
        },
        "value": {
          "id": "user:1",
          "name": "Petrov Petr"
        }
      }
    ]
  }
}
```

**Example: example for field: 140 (id task custom field type List of users)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 140,
          "name": "My test list of users field",
          "type": 14,
          "objectType": 1
        },
        "value": [
          {
            "id": "user:1",
            "name": "Petrov Petr"
          },
          {
            "id": "contact:7",
            "name": "Ivanov Ivan"
          },
          {
            "id": "group:5",
            "name": "Work group"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 150 (id task custom field type Set of directory values)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 150,
          "name": "My test set of directory values field",
          "type": 15,
          "objectType": 1,
          "directoryId": 10
        },
        "value": [
          {
            "id": 1,
            "value": "Item value one"
          },
          {
            "id": 2,
            "value": "Item value two"
          },
          {
            "id": 3,
            "value": "Item value three"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 160 (id task custom field type Task)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 160,
          "name": "My test task field",
          "type": 16,
          "objectType": 1
        },
        "value": {
          "id": 111,
          "name": "My task"
        }
      }
    ]
  }
}
```

**Example: example for field: 170 (id task custom field type Task set)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 170,
          "name": "My test task set field",
          "type": 17,
          "objectType": 1
        },
        "value": [
          {
            "id": 111,
            "name": "My task 1"
          },
          {
            "id": 112,
            "name": "My task 2"
          },
          {
            "id": 113,
            "name": "My task 3"
          }
        ]
      }
    ]
  }
}
```

**Example: example for field: 200 (id task custom field type Set of values)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 200,
          "name": "My test set of values field",
          "type": 20,
          "objectType": 1
        },
        "value": [
          "First element",
          "Two element",
          "Three element"
        ]
      }
    ]
  }
}
```

**Example: example for field: 210 (id task custom field type Files)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 210,
          "name": "My test files field",
          "type": 21,
          "objectType": 1
        },
        "value": [
          204308,
          205305
        ]
      }
    ]
  }
}
```

**Example: example for field: 220 (id task custom field type Project)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 220,
          "name": "My test project field",
          "type": 22,
          "objectType": 1
        },
        "value": {
          "id": 5,
          "name": "My project"
        }
      }
    ]
  }
}
```

**Example: example for field: 230 (id task custom field type Data tag summaries)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 230,
          "name": "My test data tag summaries field",
          "type": 23,
          "objectType": 1
        },
        "value": {
          "id": 1.2
        }
      }
    ]
  }
}
```

**Example: example for field: 240 (id task custom field type Calculated field)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 240,
          "name": "My test calculated field",
          "type": 24,
          "objectType": 1
        },
        "value": {
          "id": "Formula result"
        }
      }
    ]
  }
}
```

**Example: example for field: 250 (id task custom field type Location)**

```json
{
  "result": "success",
  "task": {
    "id": 10,
    "customFieldData": [
      {
        "field": {
          "id": 250,
          "name": "My test location field",
          "type": 25,
          "objectType": 1
        },
        "value": {
          "address": "New York",
          "longitude": 40.71041692830323,
          "latitude": -74.00097407111207
        }
      }
    ]
  }
}
```


**400** - Invalid status value

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


#### Available Fields

**Important:** **`dataTags`**, **`files`**

`actualCompletionDate`, `assignees`, `assigner`, `auditors`, `closeToDeadLine`, `counterparty`, `dataTags`, `dateOfLastUpdate`, `dateTime`, `delayedTillDate`, `description`, `duration`, `durationType`, `durationUnit`, `endDateTime`, `files`, `hasEndDate`, `hasEndTime`, `hasStartDate`, `hasStartTime`, `inFavorites`, `isDeleted`, `isSequential`, `isSummary`, `name`, `notAcceptedInTime`, `object`, `overdue`, `parent`, `participants`, `priority`, `processId`, `project`, `recurrence`, `resultChecking`, `sourceDataVersion`, `sourceObjectId`, `startDateTime`, `status`, `template`, `type`

---

### GET /task/{id}/files

**Summary:** Get task files

**Description:** This method lets you get task files

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`onlyFromDescription`** (query)
  - Flag to get files from description only


#### Responses

**200** - Successful operation

**Example: example**

```json
{
  "result": "success",
  "files": [
    {
      "id": 10,
      "size": 1024,
      "name": "My first file"
    },
    {
      "id": 20,
      "size": 2048,
      "name": "My second file"
    }
  ]
}
```


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


---

### POST /task/

**Summary:** Create task

**Description:** This method lets you create a new task

#### Request Body

**Examples:**

**example create task:**

```json
{
  "name": "New task name",
  "description": "Task description"
}
```

**example create task by object:**

```json
{
  "name": "New task name by object",
  "description": "Task description by object",
  "object": {
    "id": 1
  }
}
```

**example create task by template:**

```json
{
  "name": "New task name by template",
  "description": "Task description by template",
  "template": {
    "id": 1
  }
}
```

**example create task, set assigner and assignees:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "assigner": {
    "id": "user:1"
  },
  "assignees": {
    "users": [
      {
        "id": "user:5"
      },
      {
        "id": "contact:1"
      }
    ],
    "groups": [
      {
        "id": 3
      }
    ]
  }
}
```

**example create task, set counterparty:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "counterparty": {
    "id": 5
  }
}
```

**example create task, set status:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "status": {
    "id": 4
  }
}
```

**example create task, set priority:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "priority": "Urgent"
}
```

**example create task, set project:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "project": {
    "id": 1
  }
}
```

**example create task, set parent:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "parent": {
    "id": 1
  }
}
```

**example create task, set duration:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "duration": 5,
  "durationUnit": "Day",
  "durationType": "CalendarDays"
}
```

**example create task, set inFavorites:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "inFavorites": true
}
```

**example create task, set creation date:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "dateTime": {
    "date": "01-01-2023",
    "time": "12:15"
  }
}
```

**example create task, set dates from object:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "startDateTime": {
    "date": "01-01-2023",
    "time": "12:15"
  },
  "endDateTime": {
    "date": "01-02-2023"
  }
}
```

**example create task, set dates from string:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "startDateTime": "01-01-2023 12:15:00",
  "endDateTime": "01-02-2023 00:00:00"
}
```

**example create task, set files:**

```json
{
  "name": "New task name",
  "description": "Task description",
  "files": [
    {
      "id": 10
    },
    {
      "id": 15
    }
  ]
}
```

**example create task with set field: custom field type Line:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test string"
    }
  ]
}
```

**example create task with set field: custom field type Number:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example create task with set field: custom field type Date:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example create task with set field: custom field type Time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example create task with set field from string: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example create task with set field from object: custom field type Date and time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "date": "21-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example create task with set field: custom field type Period of time:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example create task with set field: custom field type Checkbox:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example create task with set field: custom field type List:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example create task with set field: custom field type Directory entry:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    }
  ]
}
```

**example create task with set field: custom field type Contact by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example create task with set field: custom field type Contact by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create task with set field: custom field type Employee by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example create task with set field: custom field type Employee by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example create task with set field: custom field type Counterparty by prefixedId:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example create task with set field: custom field type Counterparty by id:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example create task with set field: custom field type Group, employee, or contact:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example create task with set field: custom field type List of users:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example create task with set field: custom field type Set of directory entry:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example create task with set field: custom field type Task:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example create task with set field: custom field type Task set:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example create task with set field: custom field type Set of values:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example create task with set field: custom field type Files:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example create task with set field: custom field type Project:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example create task with set field: custom field type Location:**

```json
{
  "template": {
    "id": 1
  },
  "name": "New task name",
  "description": "Task description",
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 41,
  "error": "Status not find by id 2"
}
```


---

### POST /task/filters

**Summary:** Get list task filters

**Description:** This method lets you get list task filters

#### Responses

**200** - OK

**Example: example**

```json
{
  "result": "success",
  "filters": [
    {
      "id": ":all",
      "name": "All"
    },
    {
      "id": ":in",
      "name": "Incoming"
    },
    {
      "id": ":audit",
      "name": "Audited"
    },
    {
      "id": "40578",
      "name": "My custom filter",
      "owner": {
        "id": "user:1",
        "name": "John"
      }
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 0,
  "error": "Rest API error"
}
```


---

### POST /task/list

**Summary:** Get list of tasks

**Description:** This method lets you get a list of tasks

#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`filterId`** (string)
  - Id for task filter, get list by method '/task/filters'

- **`filters`** (array)

- **`fields`** (string)
  - Fields returned - custom field identifiers, system field names, comma-delimited. <br>*Possible for system fields:* id, name, description, priority, status, processId, resultChecking, type, assigner, parent, object, template, project, counterparty, dateTime, startDateTime, endDateTime, hasStartDate, hasEndDate, hasStartTime, hasEndTime, delayedTillDate, actualCompletionDate, dateOfLastUpdate, duration, durationUnit, durationType, overdue, closeToDeadLine, notAcceptedInTime, inFavorites, isSummary, isSequential, assignees, participants, auditors, recurrence, isDeleted, files, sourceObjectId, sourceDataVersion
  - **Available fields:** `name`, `description`, `priority`, `status`, `processId`, `resultChecking`, `type`, `assigner`, `parent`, `object`, `template`, `project`, `counterparty`, `dateTime`, `startDateTime`, `endDateTime`, `hasStartDate`, `hasEndDate`, `hasStartTime`, `hasEndTime`, `delayedTillDate`, `actualCompletionDate`, `dateOfLastUpdate`, `duration`, `durationUnit`, `durationType`, `overdue`, `closeToDeadLine`, `notAcceptedInTime`, `inFavorites`, `isSummary`, `isSequential`, `assignees`, `participants`, `auditors`, `recurrence`, `isDeleted`, `files`, `sourceObjectId`, `sourceDataVersion`

- **`sourceId`** (string)
  - Unique identifier of external application


**Examples:**

**example: without filter:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**example:  outgoing tasks and filter by start date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filterId": "out",
  "filters": [
    {
      "type": 13,
      "operator": "equal",
      "value": {
        "dateType": "otherDate",
        "dateValue": "22-03-2022"
      }
    }
  ],
  "fields": "id,name,description,startDateTime",
  "sourceId": "797f5a94-3689-4ac8-82fd-d749511ea2b2"
}
```

**example: filter by start date with time:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 13,
      "operator": "equal",
      "value": {
        "dateType": "otherRange_withTime",
        "dateFrom": "22-03-2022 00:15",
        "dateTo": "22-03-2022 03:35"
      }
    }
  ],
  "fields": "id,name,description,startDateTime"
}
```

**example: filter  by end date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 14,
      "operator": "equal",
      "value": {
        "dateType": "yesterday"
      }
    }
  ],
  "fields": "id,name,description,endDateTime"
}
```

**example: filter by assigner:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 1,
      "operator": "equal",
      "value": "user:1"
    }
  ],
  "fields": "id,name,description,assigner"
}
```

**example: filter by assignees:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 2,
      "operator": "equal",
      "value": "contact:5"
    }
  ],
  "fields": "id,name,description,assignees"
}
```

**example: filter by auditors:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 3,
      "operator": "equal",
      "value": "group:1"
    }
  ],
  "fields": "id,name,description,auditors"
}
```

**example: filter by has start date time:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 25,
      "operator": "equal",
      "value": true
    }
  ],
  "fields": "id,name,description,startDateTime"
}
```

**example: filter by processId:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 24,
      "operator": "equal",
      "value": "12"
    }
  ],
  "fields": "id,name,description,processId"
}
```

**example: filter by project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5,
      "operator": "equal",
      "value": "5"
    }
  ],
  "fields": "id,name,description,project"
}
```

**example: filter by some project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 5,
      "operator": "equal",
      "value": [
        5,
        7
      ]
    }
  ],
  "fields": "id,name,description,project"
}
```

**example: filter by counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 7,
      "operator": "equal",
      "value": 3
    }
  ],
  "fields": "id,name,description,counterparty"
}
```

**example: filter by priority:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 9,
      "operator": "equal",
      "value": "Urgent"
    }
  ],
  "fields": "id,name,description,priority"
}
```

**example: filter by status and has start time:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 10,
      "operator": "equal",
      "value": 5
    },
    {
      "type": 25,
      "operator": "equal",
      "value": true
    }
  ],
  "fields": "id,name,description,startDateTime"
}
```

**example: filter by multiple statuses:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 10,
      "operator": "equal",
      "value": [
        2,
        3
      ]
    }
  ],
  "fields": "id,name,description,status"
}
```

**example: filter by number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 57,
      "operator": "equal",
      "value": 5
    }
  ],
  "fields": "id,name,description"
}
```

**example: filter by some numbers:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 57,
      "operator": "equal",
      "value": [
        5,
        7
      ]
    }
  ],
  "fields": "id,name,description"
}
```

**example: filter by template number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 51,
      "operator": "equal",
      "value": 1
    }
  ],
  "fields": "id,name,description,template"
}
```

**example: filter by some template numbers:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 51,
      "operator": "equal",
      "value": [
        1,
        2
      ]
    }
  ],
  "fields": "id,name,description,template"
}
```

**example: filter by object number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 51,
      "operator": "equal",
      "value": 3
    }
  ],
  "fields": "id,name,description,object"
}
```

**example: filter by some object numbers:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 51,
      "operator": "equal",
      "value": [
        4,
        5
      ]
    }
  ],
  "fields": "id,name,description,object"
}
```

**example: filter by data tag entry value with custom field String:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 93,
      "operator": "equals",
      "value": "Test value",
      "subfilter": {
        "dataTagId": 6,
        "filter": {
          "type": 3108,
          "field": 20
        }
      }
    }
  ],
  "fields": "id,name,description,dataTags"
}
```

**example: filter by data tag entry value with custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 93,
      "operator": "equals",
      "value": 1,
      "subfilter": {
        "dataTagId": 6,
        "filter": {
          "type": 3105,
          "field": 110
        }
      }
    }
  ],
  "fields": "id,name,description,dataTags"
}
```

**example: filter by custom field Line:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,87",
  "filters": [
    {
      "type": 101,
      "operator": "equal",
      "value": "Test string value",
      "field": 87
    }
  ]
}
```

**example: filter by custom field List of users:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,15",
  "filters": [
    {
      "type": 113,
      "field": 15,
      "operator": "equal",
      "value": "user:50"
    }
  ]
}
```

**example: filter by custom field Employee:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 109,
      "operator": "equal",
      "value": "user:3",
      "field": 87
    }
  ],
  "fields": "id,name,description,87"
}
```

**example: filter by custom field Date:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,88",
  "filters": [
    {
      "type": 103,
      "field": 88,
      "operator": "equal",
      "value": {
        "dateType": "otherRange",
        "dateFrom": "15-11-2022",
        "dateTo": "17-11-2022"
      }
    }
  ]
}
```

**example: filter by custom field Directory entry:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,20",
  "filters": [
    {
      "type": 107,
      "field": 20,
      "operator": "equal",
      "value": "47 // Directory entry key"
    }
  ]
}
```

**example: filter by custom field Set of directory values:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,21",
  "filters": [
    {
      "type": 114,
      "field": 21,
      "operator": "equal",
      "value": "47;48;50"
    }
  ]
}
```

**example: filter by custom field Contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "filters": [
    {
      "type": 108,
      "operator": "equal",
      "value": "contact:15",
      "field": 87
    }
  ],
  "onlyChanged": false,
  "fields": "id,name,description,87"
}
```

**example: filter by custom field List:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,11",
  "filters": [
    {
      "type": 106,
      "field": 11,
      "operator": "equal",
      "value": "Main"
    }
  ]
}
```

**example: filter by custom field Number:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,5",
  "filters": [
    {
      "type": 102,
      "field": 5,
      "operator": "equal",
      "value": 999
    }
  ]
}
```

**example: filter by custom field Group, employee or contact:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,96",
  "filters": [
    {
      "type": 112,
      "field": 96,
      "operator": "equal",
      "value": "group:5"
    }
  ]
}
```

**example: filter by custom field Checkbox:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,97",
  "filters": [
    {
      "type": 105,
      "field": 97,
      "operator": "equal",
      "value": true
    }
  ]
}
```

**example: filter by custom field Task:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,98",
  "filters": [
    {
      "type": 115,
      "field": 98,
      "operator": "equal",
      "value": 10
    }
  ]
}
```

**example: filter by custom field Task set:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,99",
  "filters": [
    {
      "type": 116,
      "field": 99,
      "operator": "equal",
      "value": [
        10,
        12
      ]
    }
  ]
}
```

**example: filter by custom field Project:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,100",
  "filters": [
    {
      "type": 117,
      "field": 100,
      "operator": "equal",
      "value": 11
    }
  ]
}
```

**example: filter by custom field Counterparty:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,name,description,101",
  "filters": [
    {
      "type": 110,
      "field": 10,
      "operator": "equal",
      "value": 12
    }
  ]
}
```


#### Responses

**200** - Successful operation


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 30,
  "error": "Rest API error"
}
```


#### Available Fields

**Important:** **`files`**

`actualCompletionDate`, `assignees`, `assigner`, `auditors`, `closeToDeadLine`, `counterparty`, `dateOfLastUpdate`, `dateTime`, `delayedTillDate`, `description`, `duration`, `durationType`, `durationUnit`, `endDateTime`, `files`, `hasEndDate`, `hasEndTime`, `hasStartDate`, `hasStartTime`, `inFavorites`, `isDeleted`, `isSequential`, `isSummary`, `name`, `notAcceptedInTime`, `object`, `overdue`, `parent`, `participants`, `priority`, `processId`, `project`, `recurrence`, `resultChecking`, `sourceDataVersion`, `sourceObjectId`, `startDateTime`, `status`, `template`, `type`

---

### POST /task/{id}

**Summary:** Update task by number

**Description:** This method lets you update a task by number

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**example name update:**

```json
{
  "name": "New task name"
}
```

**example description update:**

```json
{
  "description": "New task description"
}
```

**example status update:**

```json
{
  "status": {
    "id": 6
  }
}
```

**example priority update:**

```json
{
  "priority": "Urgent"
}
```

**example project update:**

```json
{
  "project": {
    "id": 1
  }
}
```

**example parent update:**

```json
{
  "parent": {
    "id": 1
  }
}
```

**example object update:**

```json
{
  "object": {
    "id": 1
  }
}
```

**example template update:**

```json
{
  "template": {
    "id": 1
  }
}
```

**example process update:**

```json
{
  "processId": 1
}
```

**example duration update:**

```json
{
  "duration": 5,
  "durationUnit": "Day"
}
```

**example inFavorites update:**

```json
{
  "inFavorites": true
}
```

**example assigner and assignees update:**

```json
{
  "assigner": {
    "id": "user:1"
  },
  "assignees": {
    "users": [
      {
        "id": "user:5"
      },
      {
        "id": "contact:1"
      }
    ],
    "groups": [
      {
        "id": 3
      }
    ]
  }
}
```

**example update counterparty:**

```json
{
  "counterparty": {
    "id": 5
  }
}
```

**example of updating dates from an object:**

```json
{
  "startDateTime": {
    "date": "01-01-2023",
    "time": "12:15"
  },
  "endDateTime": {
    "date": "01-02-2023"
  }
}
```

**example of updating dates from a string:**

```json
{
  "startDateTime": "01-01-2023 00:05:00",
  "endDateTime": "01-02-2023 00:00:00"
}
```

**example of updating dates, setting empty values:**

```json
{
  "hasStartDate": false,
  "hasEndDate": false
}
```

**example update files:**

```json
{
  "files": [
    {
      "id": 10
    },
    {
      "id": 15
    }
  ]
}
```

**example field update: custom field type Line:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 10
      },
      "value": "Test value"
    }
  ]
}
```

**example field update: custom field type Number:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 20
      },
      "value": 99
    }
  ]
}
```

**example field update: custom field type Date:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 30
      },
      "value": {
        "date": "11-11-2021"
      }
    }
  ]
}
```

**example field update: custom field type Time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 40
      },
      "value": {
        "time": "17:55"
      }
    }
  ]
}
```

**example field update from string: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": "21-12-2021 12:15:00"
    }
  ]
}
```

**example field update frpm object: custom field type Date and time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 50
      },
      "value": {
        "date": "12-12-2021",
        "time": "12:15"
      }
    }
  ]
}
```

**example field update: custom field type Period of time:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 60
      },
      "value": {
        "from": {
          "time": "01:15"
        },
        "to": {
          "time": "04:40"
        }
      }
    }
  ]
}
```

**example field update: custom field type Checkbox:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 70
      },
      "value": true
    }
  ]
}
```

**example field update: custom field type List:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 80
      },
      "value": "Enum value"
    }
  ]
}
```

**example field update: custom field type Directory entry:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 2
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": "5"
      }
    }
  ]
}
```

**example field update: custom field type Directory entry, set empty value:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 90
      },
      "value": {
        "id": 0
      }
    },
    {
      "field": {
        "id": 95
      },
      "value": {
        "id": ""
      }
    }
  ]
}
```

**example field update: custom field type Contact by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": "contact:5"
      }
    }
  ]
}
```

**example field update: custom field type Contact by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 100
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Employee by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": "user:3"
      }
    }
  ]
}
```

**example field update: custom field type Employee by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 110
      },
      "value": {
        "id": 3
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by prefixedId:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": "contact:10"
      }
    }
  ]
}
```

**example field update: custom field type Counterparty by id:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 120
      },
      "value": {
        "id": 10
      }
    }
  ]
}
```

**example field update: custom field type Group, employee, or contact:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 130
      },
      "value": {
        "id": "group:1"
      }
    }
  ]
}
```

**example field update: custom field type List of users:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 140
      },
      "value": [
        {
          "id": "user:1"
        },
        {
          "id": "contact:7"
        },
        {
          "id": "group:5"
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of directory values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 150
      },
      "value": [
        {
          "id": 1
        },
        {
          "id": 2
        },
        {
          "id": 3
        }
      ]
    }
  ]
}
```

**example field update: custom field type Task:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 160
      },
      "value": {
        "id": 111
      }
    }
  ]
}
```

**example field update: custom field type Task set:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 170
      },
      "value": [
        {
          "id": 111
        },
        {
          "id": 112
        },
        {
          "id": 113
        }
      ]
    }
  ]
}
```

**example field update: custom field type Set of values:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 200
      },
      "value": [
        "First element"
      ]
    }
  ]
}
```

**example field update: custom field type Files:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 210
      },
      "value": [
        204308,
        205305
      ]
    }
  ]
}
```

**example field update: custom field type Project:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 220
      },
      "value": {
        "id": 5
      }
    }
  ]
}
```

**example field update: custom field type Location:**

```json
{
  "customFieldData": [
    {
      "field": {
        "id": 250
      },
      "value": {
        "address": "New York",
        "longitude": 40.71041692830323,
        "latitude": -74.00097407111207
      }
    }
  ]
}
```


#### Responses

**200** - OK

**Example: example**

```json
{
  "failures": {
    "field": "counterparty",
    "error": "Field change failed"
  }
}
```


**202** - Accepted


**404** - Task not found

**Example: example**

```json
{
  "result": "fail",
  "code": 1000,
  "error": "Task for update not found by id 1"
}
```


**405** - Method Not Allowed

**Example: example**

```json
{
  "result": "fail",
  "code": 5,
  "error": "Scope denied, method not allowed"
}
```


---

### POST /task/{id}/checklist/list

**Summary:** Get task checklist items

**Description:** This method lets you get task checklist items

#### Parameters

- **`id`** (path) **(required)**
  - Number of task


#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names, comma-delimited


#### Responses

**200** - Successful operation


**401** - Authorization failure

**Example: example**

```json
{
  "result": "fail",
  "code": 1,
  "error": "Access denied, unknown token"
}
```


---

### POST /task/{id}/comments/

**Summary:** Add comment

**Description:** This method lets you add a new comment to a task

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**Add new comment:**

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
    "users": [
      {
        "id": "user:5"
      }
    ],
    "groups": [
      {
        "id": 1
      }
    ],
    "roles": [
      "auditor",
      "assigner"
    ]
  }
}
```

**Add comment with file:**

```json
{
  "files": [
    {
      "id": 1245
    }
  ]
}
```

**Add comment with file and notify recipients:**

```json
{
  "files": [
    {
      "id": 1245
    }
  ],
  "recipients": {
    "users": [
      {
        "id": "user:5"
      }
    ]
  }
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "id": 1
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6,
  "error": "New comments not allowed in this process"
}
```


---

### POST /task/{id}/comments/list

**Summary:** Get task comments

**Description:** This method lets you get a list of comments on a task

#### Parameters

- **`id`** (path) **(required)**
  - Number of task


#### Request Body

**Properties:**

- **`offset`** (integer)
  - Offset from beginning of list

- **`pageSize`** (integer)
  - Size of requested list

- **`fields`** (string)
  - Fields returned - names, comma-delimited

  - **Available fields:** `id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, `dataTags`, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`
  - **Important:** To get data tags (analytics entries) attached to comments, include `dataTags` in the `fields` parameter

- **`typeList`** (string)

- **`resultOrder`** (array)


**Examples:**

**example:**

```json
{
  "offset": 0,
  "pageSize": 100,
  "fields": "id,description,recipients",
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


#### Responses

**200** - Successful operation

**Example: Comments from task by id 5**

```json
{
  "result": "success",
  "comments": [
    {
      "id": 1,
      "sourceObjectId": "0c091b1f-a735-44e9-a56c-43435e7a40b6",
      "sourceDataVersion": "AADJIgAAAAA=",
      "dateTime": {
        "date": "01-06-2022",
        "time": "12:25",
        "datetime": "2022-06-01T12:25Z"
      },
      "type": "Comment",
      "fromType": "None",
      "description": "Text comment",
      "task": {
        "id": 5
      },
      "project": {
        "id": 3
      },
      "owner": {
        "id": "user:2",
        "name": "Alex"
      },
      "isDeleted": false,
      "isPinned": false,
      "isHidden": false,
      "isNotRead": true,
      "recipients": {
        "users": [
          {
            "id": "contact:5",
            "name": "Ivan"
          }
        ],
        "groups": [
          {
            "id": 1,
            "name": "Develop"
          }
        ]
      },
      "reminders": [],
      "dataTags": []
    }
  ]
}
```


**500** - Internal Server Error

**Example: example**

```json
{
  "result": "fail",
  "code": 1000,
  "error": "Task not found by id 10"
}
```


---

#### Available Fields

**Important:** **`dataTags`**, **`files`**, **`recipients`**

`id`, `dateTime`, `type`, `fromType`, `description`, `task`, `project`, `contact`, `owner`, `isDeleted`, `isPinned`, `isHidden`, `isNotRead`, `recipients`, `reminders`, `dataTags`, `files`, `changeTaskStartDate`, `changeTaskExpectDate`, `changeStatus`, `sourceObjectId`, `sourceDataVersion`

---

### POST /task/{id}/comments/{commentId}

**Summary:** Updating comments

**Description:** This method lets you update a comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`commentId`** (path) **(required)**
  - Number of comment

- **`silent`** (query)
  - Silent mode


#### Request Body

**Examples:**

**Update exist comment, attach exist file:**

```json
{
  "description": "Text updated",
  "isPinned": true,
  "recipients": {
    "users": [
      {
        "id": "user:5"
      }
    ],
    "groups": [
      {
        "id": 5
      }
    ]
  },
  "files": [
    {
      "id": 115234
    }
  ]
}
```


#### Responses

**200** - OK


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 5000,
  "error": "Comment not found by id 115"
}
```


---

### POST /task/{id}/datatags/

**Summary:** Add data tag entry as new comment

**Description:** This method lets you add data tag entry as new comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of task


#### Request Body

**Examples:**

**Add data tag entry as new comment with a custom field type Line:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value"
        }
      ]
    }
  ]
}
```

**Add two data tag entry as new comment with a custom field type Line:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value 1"
        }
      ]
    },
    {
      "customFieldData": [
        {
          "field": {
            "id": 10
          },
          "value": "Test value 2"
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Date and Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 6
          },
          "value": {
            "date": "11-10-2022"
          }
        },
        {
          "field": {
            "id": 7
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with with a custom field type Date with time frame:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 65
          },
          "value": {
            "from": {
              "date": "21-12-2021",
              "time": "21:15"
            },
            "to": {
              "date": "22-12-2021",
              "time": "00:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 40
          },
          "value": {
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**Add two data tag entry as new comment with a custom field type Date and time from string:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": "21-12-2021 12:15:00"
        }
      ]
    }
  ]
}
```

**Add two data tag entry as new comment with a custom field type Date and time from object:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": {
            "date": "21-12-2021",
            "time": "12:15"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 60
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type type Checkbox:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 70
          },
          "value": true
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Directory entry:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 2
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": "5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Directory entry, set empty value:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 0
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": ""
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Contact by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": "contact:5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Contact by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Employee by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": "user:3"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Employee by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": 3
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Counterparty by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": "contact:10"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Counterparty by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": 10
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Group, employee, or contact:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 130
          },
          "value": {
            "id": "group:1"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type List of users:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 140
          },
          "value": [
            {
              "id": "user:1"
            },
            {
              "id": "contact:7"
            },
            {
              "id": "group:5"
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Set of directory values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 150
          },
          "value": [
            {
              "id": 1
            },
            {
              "id": 2
            },
            {
              "id": 3
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Task:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 160
          },
          "value": {
            "id": 111
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Task set:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 170
          },
          "value": [
            {
              "id": 111
            },
            {
              "id": 112
            },
            {
              "id": 113
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Set of values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 200
          },
          "value": [
            "First element"
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Files:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 210
          },
          "value": [
            204308,
            205305
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Project:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 220
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry as new comment with a custom field type Location:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 250
          },
          "value": {
            "address": "New York",
            "longitude": 40.71041692830323,
            "latitude": -74.00097407111207
          }
        }
      ]
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "keys": [
    15,
    16
  ],
  "commentId": 1520
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6001,
  "error": "Error add entry"
}
```


---

### POST /task/{id}/datatags/{commentId}

**Summary:** Add a data tag entry to an existing comment

**Description:** This method lets you add a data tag entry to an existing comment

#### Parameters

- **`id`** (path) **(required)**
  - Number of task

- **`commentId`** (path) **(required)**
  - Number of comment


#### Request Body

**Examples:**

**Add data tag entry to an existing comment with a custom field type Number:**

```json
{
  "dataTag": {
    "id": 1
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 20
          },
          "value": 99
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 6
          },
          "value": {
            "date": "11-10-2022"
          }
        },
        {
          "field": {
            "id": 7
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date with time frame:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 7
          },
          "value": {
            "from": {
              "date": "21-12-2021",
              "time": "21:15"
            },
            "to": {
              "date": "22-12-2021",
              "time": "00:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 40
          },
          "value": {
            "time": "17:55"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and time from string:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": "21-12-2021 12:15:00"
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Date and time from object:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 50
          },
          "value": {
            "date": "21-12-2021",
            "time": "12:15"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Period of time:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 60
          },
          "value": {
            "from": {
              "time": "01:15"
            },
            "to": {
              "time": "04:40"
            }
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type type Checkbox:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 70
          },
          "value": true
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Directory entry:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 2
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": "5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Directory entry, set empty value:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 90
          },
          "value": {
            "id": 0
          }
        },
        {
          "field": {
            "id": 95
          },
          "value": {
            "id": ""
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Contact by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": "contact:5"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Contact by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 100
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Employee by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": "user:3"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Employee by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 110
          },
          "value": {
            "id": 3
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Counterparty by prefixedId:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": "contact:10"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Counterparty by id:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 120
          },
          "value": {
            "id": 10
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Group, employee, or contact:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 130
          },
          "value": {
            "id": "group:1"
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type List of users:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 140
          },
          "value": [
            {
              "id": "user:1"
            },
            {
              "id": "contact:7"
            },
            {
              "id": "group:5"
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Set of directory values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 150
          },
          "value": [
            {
              "id": 1
            },
            {
              "id": 2
            },
            {
              "id": 3
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Task:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 160
          },
          "value": {
            "id": 111
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Task set:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 170
          },
          "value": [
            {
              "id": 111
            },
            {
              "id": 112
            },
            {
              "id": 113
            }
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Set of values:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 200
          },
          "value": [
            "First element"
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Files:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 210
          },
          "value": [
            204308,
            205305
          ]
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Project:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 220
          },
          "value": {
            "id": 5
          }
        }
      ]
    }
  ]
}
```

**Add data tag entry to an existing comment with a custom field type Location:**

```json
{
  "dataTag": {
    "id": 4
  },
  "items": [
    {
      "customFieldData": [
        {
          "field": {
            "id": 250
          },
          "value": {
            "address": "New York",
            "longitude": 40.71041692830323,
            "latitude": -74.00097407111207
          }
        }
      ]
    }
  ]
}
```


#### Responses

**201** - Created

**Example: example**

```json
{
  "result": "success",
  "keys": [
    15,
    16
  ]
}
```


**400** - Bad Request

**Example: example**

```json
{
  "result": "fail",
  "code": 6001,
  "error": "Error add entry"
}
```


---
