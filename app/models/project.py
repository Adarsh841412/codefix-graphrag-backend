from app.db.base import Base 
from datetime import datetime
from sqlalchemy import String,Boolean,Integer,Column ,DateTime,ForeignKey
from sqlalchemy.orm import relationship


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer,primary_key=True)
    name = Column(String,nullable=False)
    description = Column(String)
    created_at = Column(DateTime,default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship('User',back_populates='children')
    files = relationship("CodeFile", back_populates="project")


