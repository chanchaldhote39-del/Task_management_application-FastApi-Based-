from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.utils.settings import Settings

Base = declarative_base() #This creates base class for all models.ex.class TaskModel(Base): Without Base, SQLAlchemy won’t recognize models.

engine = create_engine(url=Settings.DB_CONNECTION) #Engine = database connection manager.It connects FastAPI ↔ PostgreSQL.
LocalSession = sessionmaker(bind= engine)

def get_db():
    session = LocalSession() 
    try:
        yield session
    finally:
        session.close()

# This is Dependency Injection in FastAPI.
# Every API request gets:
# ✅ fresh DB session
# ✅ automatically closed after work





# Creates database session factory.
# Session helps perform:
# insert
# update
# delete
# select






# Why this file?

# This file handles:
# Database connection
# Database session
# Base model

# It is placed inside utils
# because whole project will use it.