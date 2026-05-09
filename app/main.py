from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database.database import (
    engine,
    Base,
    SessionLocal
)

from app.models.task import Task
from app.models.user import User

from app.schemas.task_schema import TaskCreate

from app.schemas.user_schema import (
    UserCreate,
    UserLogin
)

from app.auth.auth_handler import (
    hash_password,
    verify_password,
    create_access_token
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@app.get("/")
async def home():
    return {
        "message": "Smart Task API Running"
    }


# CREATE TASK
@app.post("/tasks")
async def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    new_task = Task(
        title=task.title,
        description=task.description
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return {
        "message": "Task created successfully",
        "task": {
            "id": new_task.id,
            "title": new_task.title,
            "description": new_task.description
        }
    }


# GET ALL TASKS
@app.get("/tasks")
async def get_tasks(
    db: Session = Depends(get_db)
):
    tasks = db.query(Task).all()

    return tasks


# UPDATE TASK
@app.put("/tasks/{task_id}")
async def update_task(
    task_id: int,
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    existing_task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not existing_task:
        return {
            "error": "Task not found"
        }

    existing_task.title = task.title
    existing_task.description = task.description

    db.commit()

    db.refresh(existing_task)

    return {
        "message": "Task updated successfully",
        "task": {
            "id": existing_task.id,
            "title": existing_task.title,
            "description": existing_task.description
        }
    }


# DELETE TASK
@app.delete("/tasks/{task_id}")
async def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return {
            "error": "Task not found"
        }

    db.delete(task)

    db.commit()

    return {
        "message": "Task deleted successfully"
    }


# REGISTER USER
@app.post("/register")
async def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return {
            "error": "Email already exists"
        }

    hashed_password = hash_password(
        user.password
    )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }


# LOGIN USER
@app.post("/login")
async def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        return {
            "error": "Invalid email or password"
        }

    valid_password = verify_password(
        user.password,
        existing_user.password
    )

    if not valid_password:
        return {
            "error": "Invalid email or password"
        }

    access_token = create_access_token(
        data={"sub": existing_user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }