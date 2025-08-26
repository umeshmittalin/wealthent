from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models.models import Base
import os

DATABASE_URL = os.getenv("DATABASE_URL","sqlite:///./wealthgpt.db")
engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def init_db():
    Base.metadata.create_all(bind=engine)
