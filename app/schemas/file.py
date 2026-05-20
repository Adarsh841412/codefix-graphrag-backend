from pydantic import BaseModel 
from datetime import datetime 


class FileCreate(BaseModel):
    filename:str 
    language:str 
    content:str 


class FileResponse(BaseModel):
    id:int 
    filename:str 
    language:str 
    content:str 
    project_id:int 
    created_at:datetime 








