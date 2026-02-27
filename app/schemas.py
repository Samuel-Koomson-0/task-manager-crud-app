from pydantic import BaseModel, Field
from typing import Optional, Literal

TaskStatus = Literal["draft", "in_progress", "editing", "done"]

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: TaskStatus = "draft"  # ✅ NEW

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[TaskStatus] = None  # ✅ NEW
    completed: Optional[bool] = None

class TaskOut(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: TaskStatus
    completed: bool

    class Config:
        from_attributes = True