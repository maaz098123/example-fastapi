from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
#from typing import Optional,List
#from passlib.context import CryptContext
#from random import randrange
#import psycopg2
#from psycopg2.extras import RealDictCursor
#import time
#from sqlalchemy.orm import Session
from . import models
from .database import engine
from .routers import post,vote, user,auth
from .config import settings 
from fastapi.middleware.cors import CORSMiddleware



#pwd_context = CryptContext(schemes =["bcrypt"], deprecated="auto")
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

 
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


#class Post(BaseModel):
 #   title: str
  #  content: str
   # published: bool = True
    #rating: Optional[int] = None



#my_posts =[{"title":"title of post 1","content":"content of post 1","id":1},{"title":"favorite foods","content":"I like pizza","id":2}]

#def find_post(id):
 #   for p in my_posts:
  #      if p["id"] == id:
   #         return p

#def find_index_post(id):
 #   for i, p in enumerate(my_posts):
  #      if p['id'] == id:
   #      return i


app.include_router (post.router)
app.include_router (user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
def root():
    return{"message": "Welcome to my API"}

#@app.get("/sqlalchemy")
#def test_posts(db: Session = Depends(get_db)):


 #   posts = db.query(models.Post).all()
  #  return posts 

