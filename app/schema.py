from pydantic import BaseModel,conint, EmailStr
from datetime import datetime
from sqlalchemy.sql.sqltypes import TIMESTAMP
from typing import Optional

class Post(BaseModel):
    title: str
    content: str
    published: bool = True

    class Config:
        from_attributes = True 

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class PostCreate(PostBase):
    pass  # pyright: ignore[reportUndefinedVariable]

#class PostUpdate(PostBase):

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode= True  

class Post(PostBase):
    id : int
    created_at : datetime
    owner_id: int
    owner: UserOut

    class Config:
        from_attributes = True 
      

class PostOut(BaseModel):
    post: PostBase
    votes: int

    #class Config:
     #   from_attributes = True 


class UserCreate(BaseModel):
    email: EmailStr
    password: str
  

   


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id: Optional[int]


class Vote(BaseModel):
    post_id: int
    dir : int


