from pydantic import BaseModel

class Task(BaseModel):
    id:int 
    title:str
    description : str
    is_completed:str

class TaskResponse(Task):
    id: int

    class Config:
        orm_mode = True