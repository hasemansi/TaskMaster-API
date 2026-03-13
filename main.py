from fastapi import FastAPI,Depends
from models import Task
from database import SessionLocal,engine
import schemas
from sqlalchemy.orm import Session

app=FastAPI()

schemas.Base.metadata.create_all(bind=engine)

def get_db():
      db=SessionLocal()
      try:
            yield db
      finally:
            db.close()


@app.get('/')
def greet():
    return ("My First FastAPI Project (TaskMaster API)......!!!")

# get all task
@app.get('/task')
def get_all_task(db:Session=Depends(get_db)):
      db_tasks=db.query(schemas.Task).all()
      return db_tasks
      

#get task by id
@app.get("/task/{id}")
def get_task_byId(id:int,db:Session=Depends(get_db)):
      db_task=db.query(schemas.Task).filter(schemas.Task.id==id).first()
      if db_task:
            return db_task
      else:
            return "Task not found"
      
# add Task
@app.post("/addTask")
def add_task(task:Task,db:Session=Depends(get_db)):
      new_task=schemas.Task(
            title = task.title,
            description=task.description,
            is_completed=task.is_completed
      )

      db.add(new_task)
      db.commit()
      db.refresh(new_task)

      return new_task
      
# update task by id
@app.put("/updateTask/{id}")
def updateTask(id:int,task:Task,db:Session=Depends(get_db)):
       db_task=db.query(schemas.Task).filter(schemas.Task.id==id).first()

       if not db_task :
             return "Task not found"
       
       db_task.title=task.title,
       db_task.description=task.description,
       db_task.is_completed=task.is_completed

       db.commit()
       db.refresh(db_task)

       return db_task

#delete the task
@app.delete("/deleteTask/{id}")
def deleteTask(id:int,db:Session=Depends(get_db)):
      db_task=db.query(schemas.Task).filter(schemas.Task.id==id).first()

      if not db_task:
            return {"message":"Task not Found"}
      
      db.delete(db_task)
      db.commit()

      return {
            "message":"Task deleted successfully...!!"
      }