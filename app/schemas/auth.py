from pydantic import BaseModel,Field,EmailStr

class UserRegisterRequest(BaseModel):
    username:str = Field(min_length=4,max_length=12,description="Enter your username")
    email:EmailStr=Field(description="Enter your email")
    password:str=Field(description="Enter your hashed password")


class UserLoginRequest(BaseModel):
    username:str 
    password:str 


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class CurrentUserResponse(BaseModel):
    id: int
    username: str
    email: str












