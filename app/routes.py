from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .db import SessionLocal
from . import schemas, crud

router = APIRouter(prefix="/tasks", tags=["tasks"])

# Dependency: gives each request its own DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("", response_model=schemas.TaskOut, status_code=201)
def create_task(payload: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, payload)

@router.get("", response_model=list[schemas.TaskOut])
def list_tasks(
    completed: bool | None = Query(default=None),
    db: Session = Depends(get_db)
):
    return crud.get_tasks(db, completed=completed)

@router.get("/{task_id}", response_model=schemas.TaskOut)
def read_task(task_id: str, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.patch("/{task_id}", response_model=schemas.TaskOut)
def patch_task(task_id: str, payload: schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return crud.update_task(db, task, payload)

@router.delete("/{task_id}", status_code=204)
def remove_task(task_id: str, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    crud.delete_task(db, task)
    return None