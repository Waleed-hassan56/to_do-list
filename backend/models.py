from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Todo(BaseModel):
    title: str  # Title -> title
    description: Optional[str] = ""
    completed: bool = False
    created_at: str = datetime.now().isoformat()
    due_date: Optional[str] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    due_date: Optional[str] = None