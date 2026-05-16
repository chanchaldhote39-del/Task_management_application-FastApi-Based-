from pydantic import BaseModel
# DTO validates request body.
class TaskSchema(BaseModel):
    id:int
    title: str
    description: str
    is_completed: bool = False


class TaskResponseSchema(BaseModel):
    id : int
    title: str
   



# Pydantic checks:
# ✅ title is string
# ✅ description is string
# ✅ invalid data rejected

# | Model          | DTO              |
# | -------------- | ---------------- |
# | Database table | API validation   |
# | SQLAlchemy     | Pydantic         |
# | DB operations  | Request/response |
