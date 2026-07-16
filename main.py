from typing import Optional, List
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from database.database import SessionLocal, engine
import database.models as models
import database.schemas as schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Basic CRUD API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", tags=["root"])
def read_root():
    return {"message": "Task CRUD API"}


@app.post("/tasks/", response_model=schemas.TaskResponse, tags=["Tasks"])
def create_Task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    db_task = models.Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.get("/tasks/", response_model=List[schemas.TaskResponse], tags=["Tasks"])
def list_Tasks(search: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(models.Task)
    if search:
        query = query.filter(models.Task.name.ilike(f"%{search}%"))

    return query.all()


@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse , tags=["Tasks"])
def get_Task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@app.put("/tasks/{task_id}", response_model=schemas.TaskUpdate, tags=["Tasks"])
def update_Task(task_id: int, updated: schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    for field, value in updated.model_dump().items():
        setattr(task, field, value)
    
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_Task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()
    return {"detail": "Task deleted"}