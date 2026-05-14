from app.db.base import Base 
from sqlalchemy import Column ,Integer , String ,Boolean,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,nullable=False)
    email = Column(String,unique=True ,nullable=False)
    hashed_password = Column(String,nullable=False)
    is_active = Column(Boolean,default=True)
    create_at = Column(DateTime,default = datetime.utcnow)
    children= relationship('Project',back_populates="owner")
