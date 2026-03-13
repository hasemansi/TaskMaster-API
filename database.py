from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL="mysql+pymysql://root:root123@localhost/taskmaster"

engine=create_engine(DB_URL)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)