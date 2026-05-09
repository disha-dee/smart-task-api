# Smart Task API 🚀

A backend Task Management API built using FastAPI, SQLAlchemy, SQLite, JWT Authentication, and Pytest.

## Features

- User Registration
- User Login
- JWT Token Generation
- Create Tasks
- Read Tasks
- Update Tasks
- Delete Tasks
- SQLite Database
- SQLAlchemy ORM
- Pydantic Validation
- Automated API Testing using Pytest

---

# Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Pytest

---

# Project Structure

```bash
smart-task-api
│
├── app
│   ├── auth
│   ├── database
│   ├── models
│   ├── schemas
│   └── main.py
│
├── tests
│   └── test_main.py
│
├── .gitignore
├── README.md
└── pyproject.toml
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/smart-task-api.git
```

---

## Move Into Project

```bash
cd smart-task-api
```

---

## Create Virtual Environment

```bash
uv venv
```

---

## Activate Virtual Environment

### Mac/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
uv sync
```

---

# Run FastAPI Server

```bash
uv run uvicorn app.main:app --reload
```

---

# Swagger API Docs

Open in browser:

```bash
http://127.0.0.1:8000/docs
```

---

# Run Tests

```bash
uv run pytest
```

---

# API Endpoints

| Method | Endpoint    | Description   |
| ------ | ----------- | ------------- |
| POST   | /register   | Register User |
| POST   | /login      | Login User    |
| POST   | /tasks      | Create Task   |
| GET    | /tasks      | Get All Tasks |
| PUT    | /tasks/{id} | Update Task   |
| DELETE | /tasks/{id} | Delete Task   |

---

# Sample Register Request

```json
{
  "username": "kdisha",
  "email": "kdisha@gmail.com",
  "password": "123456"
}
```

---

# Sample Task Request

```json
{
  "title": "Learn FastAPI",
  "description": "Build backend project"
}
```

---

# Future Improvements

- PostgreSQL Integration
- Alembic Migrations
- Async FastAPI
- Docker Support
- CI/CD Pipeline
- Role-Based Authentication
- Pagination & Filtering

---

# Author

Kdisha Chandra
