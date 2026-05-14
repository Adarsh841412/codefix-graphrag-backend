from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token
from app.db.postgres import get_db
from fastapi import Depends 
from app.models.user import User
from app.core.security import hash_password
from fastapi import HTTPException


def create_user(db:Session,username:str,email:str,password:str):
      
      hashed_password = hash_password(password)
      user = User(username=username,email=email,hashed_password=hashed_password)
      db.add(user)
      db.commit()
      db.refresh(user)
      return user 



def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()

    if not user:
         raise HTTPException(status_code=401,detail="user not exist")


    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401,detail="Unauthorizes access password in wrong ")

    return user



def login_user(db: Session, username: str, password: str):
    user = authenticate_user(db, username, password)

    if not user:
        return None

    token = create_access_token(
        data={"sub": user.email}
    )

    return token