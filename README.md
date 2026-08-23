# 📝 To-Do List REST API

A CRUD REST API built with FastAPI and SQLite for managing to-do tasks.

---

## 🚀 Features

- ✅ **Create Task** — Add new tasks
- 📋 **Read Tasks** — Get all tasks or single task by ID
- ✏️ **Update Task** — Update existing tasks
- 🗑️ **Delete Task** — Delete tasks
- 🔍 **Data Validation** — Pydantic models for request/response validation
- ⚠️ **Error Handling** — Proper HTTP status codes and error messages

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| FastAPI | Web framework for building REST APIs |
| Pydantic | Data validation and serialization |
| SQLite | Lightweight database for storage |
| Uvicorn | ASGI server for running FastAPI |

---

## ⚙️ Installation

1. Clone the repository
```bash
git clone https://github.com/harshitbisen10/todo-list-api.git
cd todo-list-api
```

2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install fastapi uvicorn
```

4. Run the application
```bash
uvicorn main:app --reload
```

5. Open API docs in browser

http://127.0.0.1:8000/docs


---

## 📁 Project Structure

todo-list-api/
├── main.py # FastAPI application and endpoints
├── database.py # SQLite database connection and setup
└── schemas.py # Pydantic models for validation


---

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get single task |
| POST | /tasks | Create new task |
| PUT | /tasks/{id} | Update task |
| DELETE | /tasks/{id} | Delete task |

---

## 👨‍💻 Developed By

**Harshit Bisen**
MCA — Oriental Institute of Science and Technology, Bhopal
📧 harshitbisen02@gmail.com
