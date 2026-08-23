from fastapi import FastAPI, HTTPException
from database import create_tables, get_db
from schemas import TaskCreate, TaskUpdate, TaskResponse

app = FastAPI(
    title="To-Do List REST API",
    description="A CRUD REST API for managing to-do tasks.",
    version="1.0.0"
)


# Create database table when application starts
@app.on_event("startup")
def startup():
    create_tables()


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "To-Do List API is running"
    }


# CREATE - Create a new task
@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate):
    connection = get_db()

    cursor = connection.execute(
        """
        INSERT INTO todos (title, done)
        VALUES (?, ?)
        """,
        (task.title, task.done)
    )

    connection.commit()

    task_id = cursor.lastrowid

    connection.close()

    return {
        "id": task_id,
        "title": task.title,
        "done": task.done
    }


# READ - Get all tasks
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    connection = get_db()

    tasks = connection.execute(
        "SELECT id, title, done FROM todos"
    ).fetchall()

    connection.close()

    return [
        {
            "id": task["id"],
            "title": task["title"],
            "done": bool(task["done"])
        }
        for task in tasks
    ]


# READ - Get a single task
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    connection = get_db()

    task = connection.execute(
        "SELECT id, title, done FROM todos WHERE id = ?",
        (task_id,)
    ).fetchone()

    connection.close()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "id": task["id"],
        "title": task["title"],
        "done": bool(task["done"])
    }


# UPDATE - Update an existing task
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate):
    connection = get_db()

    existing_task = connection.execute(
        "SELECT id FROM todos WHERE id = ?",
        (task_id,)
    ).fetchone()

    if existing_task is None:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    connection.execute(
        """
        UPDATE todos
        SET title = ?, done = ?
        WHERE id = ?
        """,
        (task.title, task.done, task_id)
    )

    connection.commit()
    connection.close()

    return {
        "id": task_id,
        "title": task.title,
        "done": task.done
    }


# DELETE - Delete an existing task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    connection = get_db()

    existing_task = connection.execute(
        "SELECT id FROM todos WHERE id = ?",
        (task_id,)
    ).fetchone()

    if existing_task is None:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    connection.execute(
        "DELETE FROM todos WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()

    return {
        "message": "Task deleted successfully"
    }
