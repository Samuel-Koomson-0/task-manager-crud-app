from sqlalchemy.orm import Session
from . import models, schemas

def create_task(db: Session, payload: schemas.TaskCreate):
    task = models.Task(
        title=payload.title.strip(),
        description=payload.description.strip() if payload.description else None,
        status=payload.status,  # NEW
        completed=(payload.status == "done"),  # keep consistent
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_tasks(db: Session, completed: bool | None = None):
    q = db.query(models.Task)
    if completed is not None:
        q = q.filter(models.Task.completed == completed)
    return q.order_by(models.Task.created_at.desc()).all()

def get_task(db: Session, task_id: str):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def update_task(db: Session, task: models.Task, payload: schemas.TaskUpdate):
    if payload.title is not None:
        task.title = payload.title.strip()

    if payload.description is not None:
        task.description = payload.description.strip() if payload.description else None

    if payload.status is not None:
        task.status = payload.status
        task.completed = (payload.status == "done")

    if payload.completed is not None:
        task.completed = payload.completed
        if payload.completed:
            task.status = "done"

    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: models.Task):
    db.delete(task)
    db.commit()