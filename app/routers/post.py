from ..import models,schema,oauth2
from fastapi import FastAPI,Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from typing import List,Optional
from sqlalchemy import func,label


router = APIRouter(
    prefix="/posts",
    tags=['Posts'] 

)



@router.get("/", response_model= List[schema.PostOut])
def get_posts(db: Session = Depends(get_db), current_user:int = Depends(oauth2.get_current_user),Limit: int = 10, skip: int=0, search: Optional[str] =""):
    #cursor.execute("""SELECT * FROM post """)
    #posts = cursor.fetchall()
        
    posts= db.query(models.Post).filter(models.Post.title.contains(search)).limit(Limit).offset(skip).all()
    
    results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()
    print(results)

    #response=[
     #   {"post":post, "votes":votes}
      #  for post, votes in results
    #
    return [{"post": post, "votes": votes} for post, votes in results]

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schema.Post)
def create_posts(post: schema.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
   # post_dict = post.dict()
  #  post_dict ['id'] =  randrange(0,  100000)
   # my_posts.append(post_dict)
   #cursor.execute("""INSERT INTO post(title,content,published) VALUES (%s,%s,%s) RETURNING *""",(post.title, post.content, post.published))
   #new_post = cursor.fetchone()

   #conn.commit()

    new_post = models.Post(owner_id = current_user.id,**post.dict ())
    #new_post = models.Post(title=post.title, content=post.content, published=post.published) 
    
  
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
      
    
    return new_post


@router.get("/{id}", response_model=schema.PostOut)
def get_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    
    #cursor.execute("""SELECT * from post WHERE id = %s """, (str(id)))
    #post = cursor.fetchone()
    #print(post)

    #post = find_post(int(id))

    #post= db.query(models.Post).filter(models.Post.id == id).first()

    post = results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()
    
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'post with id: {id} was not found') 
    
    
    if post.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform request")

    return{"post_detail": post}

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db:Session = Depends(get_db), current_user :int = Depends(oauth2.get_current_user)):
   # cursor.execute("""DELETE FROM post WHERE id= %s returning *""", (str(id),))
   # delete_post = cursor.fetchone()
   # conn.commit()
    #index = find_index_post(id)
    post = db.query(models.Post).filter(models.Post.id == id).first()
    
    

    #if post.first() == None:
     #   raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id:{id} does not exist")
    #my_posts.pop(index)
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not Authorized to perform rrequest")
    
    post.delete(synchronize_session = False)
    db.commit()
    


    return Response(status_code=status.HTTP_204_NO_CONTENT)
    
    #post.delete(synchronize_session = False)

@router.put("/{id}")
def update_post(id:int, updated_post: schema.PostCreate, db: Session = Depends(get_db), current_user:int=Depends(oauth2.get_current_user)):
    #cursor.execute(""" UPDATE post SET title=%s, content=%s, published=%s WHERE id=%s returning  *""",(post.title, post.content, post.published,(str(id))))
    
    #updated_post = cursor.fetchone()
    #conn.commit()    
    
    post_query = db.query(models.Post).filter(models.Post.id == id).first()
    
    post = post_query.first()

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id:{id} does not exist")
    

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not Authorized to perform rrequest")
    


   
    post_query.update(updated_post.dict(), synchronize_session=False) 
    
    db.commit()

    return post_query.first()