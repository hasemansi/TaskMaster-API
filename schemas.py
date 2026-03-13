from sqlalchemy import Column , Integer,String
from sqlalchemy.ext.declarative import declarative_base

Base=declarative_base()

class Task(Base):

    __tablename__=('task')

    id = Column(Integer,primary_key=True,index=True)
    title=Column(String(100))
    description=Column(String(100))
    is_completed=Column(String(100))