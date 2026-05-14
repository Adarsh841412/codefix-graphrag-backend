from pydantic_settings import BaseSettings
from fastapi import APIRouter
class Settings(BaseSettings):
    APP_NAME:str 
    APP_VERSION:str 
    DEBUG:bool 
    POSTGRES_USER:str 
    POSTGRES_PASSWORD:str 
    POSTGRES_URL:str
    SECRET_KEY:str
    refresh_secret_key : str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES : int
    REFRESH_TOKEN_EXPIRE_MINUTES : int
    class Config:
        env_file = ".env"
        # case_sensitive = True
   



settings = Settings() 
# print(settings)
# router = APIRouter() 

# @router.get("/x/")
# async def exec_setting():
#     print(settings)
#     return "this is settings"