from pydantic import BaseModel 
from datetime import datetime
class ProjectCreate(BaseModel):
    name:str 
    description:str | None = None 


class ProjectResponse(BaseModel):
    id:int 
    name:str 
    description:str | None 
    created_at:datetime 
    user_id:int 
    
    class Config:
        from_attributes = True 
