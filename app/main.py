from fastapi import FastAPI ,Depends
from dotenv import load_dotenv 
from app.core.config import settings 
from app.api.v1.health import router as health_router
from app.api.v1.auth import router as auth_router
from app.api.v1.projects import router as project_router
from app.api.v1.files import router as files_router 
from app.core.security import *
from fastapi import Query 
from typing import Annotated 
from app.schemas.auth import UserRegisterRequest 
import os 
load_dotenv() 

from app.models.project import Project
app = FastAPI(
    title = settings.APP_NAME,
    description=os.getenv("APP_DESCRIPTION", "A backend for CodeFix GraphRAG"),
    version=os.getenv("APP_VERSION","0.1.0")
) 




@app.get("/")
def home():
    print("Hello World")
    print(app.title)
    print(app.version)
    print(app.description)
    return "all is good "


# * health router 

app.include_router(health_router) 
app.include_router(auth_router)
app.include_router(project_router)
app.include_router(files_router)



from app.core.security import get_current_user

@app.get("/current_user/")
async def get_user(current_user:str=Depends(get_current_user)):
    return current_user 
   
