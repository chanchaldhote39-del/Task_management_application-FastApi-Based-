from fastapi import APIRouter, Depends,status
from src.tasks import controller
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session

# Why router?

# Router organizes APIs module-wise.
# Instead of putting all APIs in main.py,
# we separate task-related APIs.

# db = Depends(get_db) 
# FastAPI automatically gives database session.
# No need to manually create session every time.


task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create" ,response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db :Session):
    return controller.create_task(body,db)

@task_routes.get("/all_task",response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_task(db :Session):
    return controller.get_task(db)

@task_routes.get("/one_task/{task_id}",response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id:int,db :Session):
    return controller.get_one_task(task_id, db)

@task_routes.put("/update_task/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int,db :Session):
    return controller.update_task(body,task_id, db)

@task_routes.delete("/delete_task/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db :Session):
    return controller.delete_task(task_id, db)