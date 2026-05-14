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




# @app.get("/create_user")
# async def create_user(user:Annotated[UserRegisterRequest , Query(description="Enter user detail ")],db:Session=Depends(get_db)):
#     from app.core.security import create_access_tokens
#     print(type(user))
#     u1 = User(username=user.username,email=user.email,hashed_password=user.hashed_password)
#     db.add(u1)
#     db.commit()
#     return user 
    


# @app.get("/check_users")
# async def get_user(db:Session=Depends(get_db)):
    
#     data = db.query(User).all()[0]
#     user_data =  {
#   "username": data.username,
#   "email": data.email,
#   "hashed_password": data.hashed_password
# }
#     print(create_access_tokens(user_data))
#     return "all set "

