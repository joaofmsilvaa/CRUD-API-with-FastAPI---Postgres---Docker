from typing import Optional
from pydantic import BaseModel, ConfigDict

class TaskBase(BaseModel):
    name: str
    description: Optional[str] = None
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

