# ToDo List Backend (Flask + SQLAlchemy)

Simple REST API for managing Users and ToDo items. Built with Flask and SQLAlchemy using SQLite database. This project is focused to be straightforward and easy to run locally.

## Tech Stack
- Python >= 3.10
- Flask 3.1
- Flask-SQLAlchemy 3.1
- SQLite

---

## 1 Setup Instructions

### A. Clone
You can clone this repository or download as ZIP.

```bash
git clone https://github.com/argalusmp/todolist_indomonangjadi.git
cd todolist_indomonangjadi
```

### B. Create Virtual Environment
- Windows (PowerShell):
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

- macOS/Linux:
```bash
python -m venv venv
source venv/Scripts/activate
```

### C. Install Dependencies
```bash
pip install -r requirements.txt
```

### D. Configure Database
By default, the app uses SQLite file `app_todolist.db` in project root, configured in `config.py`, and auto generate when app running for the first time --- You can use like DBeaver(upload .db file to DBeaver SQLite) for see Database with UI based.

Tips:
- To reset database, stop the app and delete `app_todolist.db`, then run again to recreate tables.

### E. Run the Application
Simple run:
```bash
python app.py
```

The API will be available at:
```
http://127.0.0.1:5000
```

---

## 2 Data Model

- User:
  - id (int), name (string, unique, required), email (string, required), created_at (datetime), updated_at (datetime)
- ToDo:
  - id (int), name (string, required), is_active (bool, default: true), user_id (int, FK to users.id, required), created_at (datetime), updated_at (datetime)

---

## 3 API Documentation

Base URL:
```
http://127.0.0.1:5000
```

Headers:
- Content-Type: application/json

### A. Users

1) GET /users
- Description: Get list of all users.

Example cURL:
```bash
curl -X GET http://127.0.0.1:5000/users
```

Postman:
- Method: GET
- URL: http://127.0.0.1:5000/users

Success response (200):
```json
{
  "status": "success",
  "message": "List of users",
  "data": [
    {
      "id": 1,
      "name": "budi",
      "email": "budi@example.com",
      "created_at": "2025-01-01T10:00:00",
      "updated_at": "2025-01-01T10:00:00"
    }
  ]
}
```

2) POST /users
- Description: Create new user.
- Constraints: `name` required, unique; `email` required.

Request body:
```json
{
  "name": "budi",
  "email": "budi@example.com"
}
```

Example cURL:
```bash
curl -X POST http://127.0.0.1:5000/users ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"budi\",\"email\":\"budi@example.com\"}"
```
(macOS/Linux)
```bash
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"budi","email":"budi@example.com"}'
```

Postman:
- Method: POST
- URL: http://127.0.0.1:5000/users
- Body: raw, JSON
- JSON: as above in "-d"

Success response (201):
```json
{
  "status": "success",
  "message": "User created successfully",
  "data": {
    "id": 1,
    "name": "budi",
    "email": "budi@example.com"
  }
}
```

Validation errors (400):
```json
{
  "status": "error",
  "message": "Name is required",
  "data": null
}
```
or
```json
{
  "status": "error",
  "message": "Name already exists",
  "data": null
}
```

### B. ToDos

1) GET /todos
- Description: Get list of all todos.

Example cURL:
```bash
curl -X GET http://127.0.0.1:5000/todos
```

Postman:
- Method: GET
- URL: http://127.0.0.1:5000/todos

Success response (200):
```json
{
  "status": "success",
  "message": "List of todos",
  "data": [
    {
      "id": 1,
      "name": "Buy milk",
      "is_active": true,
      "user_id": 1,
      "created_at": "2025-01-01T10:05:00",
      "updated_at": "2025-01-01T10:05:00"
    }
  ]
}
```

2) POST /todos
- Description: Create new todo for a user.
- Constraints: `name` required; `user_id` required and must exist.

Request body:
```json
{
  "name": "Buy milk",
  "user_id": 1
}
```

Example cURL:
```bash
curl -X POST http://127.0.0.1:5000/todos ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Buy milk\",\"user_id\":1}"
```
(macOS/Linux)
```bash
curl -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"name":"Buy milk","user_id":1}'
```

Postman:
- Method: POST
- URL: http://127.0.0.1:5000/todos
- Body: raw, JSON
- JSON: as above in "-d"

Success response (201):
```json
{
  "status": "success",
  "message": "ToDo created successfully",
  "data": {
    "id": 1,
    "name": "Buy milk",
    "is_active": true,
    "user_id": 1
  }
}
```

Errors:
- Missing fields (400)
```json
{
  "status": "error",
  "message": "User ID is required",
  "data": null
}
```
- User not found (404)
```json
{
  "status": "error",
  "message": "User not found",
  "data": null
}
```

3) DELETE /todos/{id}
- Description: Delete a todo by id.

Example cURL:
```bash
curl -X DELETE http://127.0.0.1:5000/todos/1
```

Postman:
- Method: DELETE
- URL: http://127.0.0.1:5000/todos/1

Success response (200):
```json
{
  "status": "success",
  "message": "ToDo deleted successfully",
  "data": null
}
```

Not found (404):
```json
{
  "status": "error",
  "message": "ToDo not found",
  "data": null
}
```

---

## 4 Tutorial How to Use For The First Time (Step by Step)

1. Start server: `python app.py`
2. Create a user (with Postman):
   - POST /users with raw JSON `{ "name": "budi", "email": "budi@example.com" }`
3. Create a todo:
   - POST /todos with raw JSON `{ "name": "Buy milk", "user_id": 1 }`
4. List users/todos:
   - GET /users, GET /todos
5. Delete a todo:
   - DELETE /todos/1

---

## 5 Notes

- Responses use a consistent shape: `{ status, message, data }`.
- Datetime fields are returned in ISO format.
- If you want to start clean, delete `app_todolist.db` then rerun the app.

---