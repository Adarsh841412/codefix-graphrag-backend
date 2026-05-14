from sqlalchemy import create_engine
from dotenv import load_dotenv 
from sqlalchemy.orm import sessionmaker
load_dotenv() 
import os 
# from app.db.base import Base
postgre_url = os.getenv('POSTGRES_URL')

engine = create_engine(postgre_url)

SessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)



def get_db() :
    db = SessionLocal() 
    try :
        yield db 
    finally :
        db.close() 






















