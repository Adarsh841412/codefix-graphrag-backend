from datetime import datetime, timedelta
from typing import Annotated
from app.db.postgres import get_db 
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.util import deprecated
from starlette import status
from app.models import User 
from dotenv import load_dotenv
load_dotenv()
import os 
from app.core.config import settings
import json 
from sqlalchemy import select



pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login/")   # OAuth 2.0 OAuth2PasswordBearer(tokenUrl="auth/login/") in FastAPI creates a dependency that extracts bearer token from the Authorization header.



def hash_password(password: str):

    return pwd_context.hash(password)




def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)




def create_access_token(data: dict):
    to_encode = data.copy()
    print(to_encode)
    expire = datetime.utcnow() + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )


from fastapi import Request


async def get_current_user(request:Request,db:Session=Depends(get_db),token:str = Depends(oauth2_scheme)):
 
    try :
         payload = jwt.decode(
             token,
             settings.SECRET_KEY,
             settings.ALGORITHM
         )
         email = payload.get('sub')
         
         if email is None:
            raise  HTTPException(status_code=401, detail="invalid token ")

    except JWTError:
        raise HTTPException(status_code=401,detail="invalid token ")
  
    user = db.query(User).filter_by(email=email).first() 
    user = db.execute(select(User.username,User.email,User.id,User.create_at,User.is_active).where(User.email== email)).mappings().first() 

    return user   
    
    

   