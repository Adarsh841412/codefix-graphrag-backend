from fastapi import APIRouter ,Depends,HTTPException
from app.schemas.auth import UserRegisterRequest,UserLoginRequest
from sqlalchemy.orm import Session 
from app.db.postgres import get_db
from app.services.auth_services import create_user,login_user 
from typing import Annotated 
from fastapi import Body 
router = APIRouter(prefix="/auth",tags=["auth"]) 


@router.post("/register/")
def register_user(payload:Annotated[UserRegisterRequest,Body()],db:Session=Depends(get_db)):

    return create_user(db=db , username=payload.username,email=payload.email,password=payload.password)



@router.post("/login/")
def login(payload:Annotated[UserLoginRequest,Body()],db:Session=Depends(get_db)):
    print(payload.password)
    token = login_user(
        db = db ,
        username = payload.username ,
        password = payload.password 
    )
    if not token:
        raise HTTPException(status_code=404,detail="invalid credentials")
    
 
    return {
        "access_token": token,
        "token_type": "bearer"
    }







