from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException

# Controller contains business logic.

def create_task(body:TaskSchema, db=Session):
    data = body.model_dump() #Converts Pydantic object → dictionary.
    new_task = TaskModel(title = data["title"],
                         description=data["description"],
                         is_completed = data["is_completed"]
                         )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task) #After insert, refresh fetches updated data from DB.

    return new_task
            


def get_task(db:Session):
    all_tasks = db.query(TaskModel).all()
    return all_tasks
    
def get_one_task(task_id:int,db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id Is Incorrect")
    
    return one_task
            

def update_task(body:TaskSchema,task_id:int, db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id Is Incorrect")
    
    
    body = body.model_dump()
    for field,value in body.items():
        setattr(one_task, field, value)

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task
            

def delete_task(task_id:int, db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id Is Incorrect")
    
    db.delete(one_task)
    db.commit()

    return None
