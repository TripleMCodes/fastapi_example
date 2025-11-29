from .. import models, schemas, utils, oauth2
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import Base, Posts, Users
from typing import Optional, List
from app.schemas import PostCreate, Post, UserCreate, UserOut, PostOut
from sqlalchemy import func

router = APIRouter(
    prefix="/posts",
    tags=['Posts']
)


# @router.get("/") 
# def root(): #function
#     return {'message': "I am here!"} , response_model=List[Post]

# @router.get('/', response_model=List[PostOut]) 
# def get_posts(db: Session = Depends(get_db), current_user: schemas.TokenData = Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, search: Optional[str] = ""):
    # print(limit)
    # posts = db.query(Posts).filter(Posts.title.contains(search)).limit(limit).offset(skip).all()

    # results = db.query(models.Posts, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).all()
    # # print(f"this is the query: {resul ts}")
    # return results  , response_model=List[PostOut]

@router.get('/', response_model=List[PostOut])
def get_posts(
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
    limit: int = 10, skip: int = 0, search: Optional[str] = ""
):
    results = (
        db.query(models.Posts, func.count(models.Vote.post_id).label("votes"))
        .join(models.Vote, models.Vote.post_id == models.Posts.id, isouter=True)
        .filter(models.Posts.title.contains(search))
        .group_by(models.Posts.id)
        .limit(limit)
        .offset(skip)
        .all()
    )

    output = []
    for post, votes in results:
        output.append({
            "post": post,  # KEEP THE SQLALCHEMY OBJECT
            "votes": votes
        })

    return output

  

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=Post) 
def create_post(post: PostCreate, db: Session = Depends(get_db), current_user: schemas.TokenData = Depends(oauth2.get_current_user)):
    
    new_post = models.Posts(owner_id=current_user.id,**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    # post = post.dict()
    # title = post["title"]
    # content = post["content"]
    # published = None

    # if post["published"] != None:
    #     published = post["published"]
    #     query = f"INSERT INTO {posts_table} (title, content, published) VALUES (%s, %s, %s);"
    #     print("It's not none")
    # else:
    #     query = f"INSERT INTO {posts_table} (title, content) VALUES (%s, %s);"
    #     print("It is none")
        
    # conn = get_connection()
    # if conn is None:
    #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail="DB connection failed")

    # cursor = conn.cursor()
    # try:
    #     if published != None:
    #         print("published is not None")
    #         cursor.execute(query, (title, content, published))
    #     else:
    #         print("published is None")
    #         cursor.execute(query, (title, content))
    #     conn.commit()
    #     new_id = cursor.lastrowid
    # except Exception as e:
    #     conn.rollback()
    #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    # finally:
    #     cursor.close()
    #     conn.close()

    return new_post 
 

# @router.get('/{id}', response_model=List[PostOut])
# def get_post(id:int, db: Session = Depends(get_db) , current_user: schemas.TokenData = Depends(oauth2.get_current_user)):

#     print(current_user)
#     #post = db.query(models.Posts).filter(models.Posts.id == id).first()

#     results = (
#         db.query(models.Posts, func.count(models.Vote.post_id).label("votes"))
#         .join(models.Vote, models.Vote.post_id == models.Posts.id, isouter=True).filter(models.Posts.id == id).first()
#     )  
 
#     if not results:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
#     # if post.owner_id != current_user.id:
#     #     raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, details="Not authorized to perform requested action.")

#     # query = f"SELECT * FROM {posts_table} WHERE id = %s;"
#     # conn = get_connection()

#     # if conn is None:
#     #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail="DB connection failed")
    
#     # cursor = conn.cursor()
#     # try:
#     #     cursor.execute(query, (id,))
#     #     post = cursor.fetchone()
#     # except Exception as e:
#     #     conn.rollback()
#     #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
#     # finally:
#     #     cursor.close()
#     #     conn.close()

#     output = []
#     for post, votes in results:
#         output.append({
#             "post": post,  
#             "votes": votes
#         })

#     return output

@router.get('/{id}', response_model=PostOut)
def get_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user)
):
    result = (
        db.query(models.Posts, func.count(models.Vote.post_id).label("votes"))
        .join(models.Vote, models.Vote.post_id == models.Posts.id, isouter=True)
        .filter(models.Posts.id == id)
        .group_by(models.Posts.id)
        .first()
    )

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id {id} not found"
        )

    post, votes = result

    return {
        "post": post,
        "votes": votes
    }


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int, db: Session = Depends(get_db), current_user: schemas.TokenData = Depends(oauth2.get_current_user)):
    
    deleted_post = db.query(models.Posts).filter(models.Posts.id == id)
    post = deleted_post.first()

    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, details="Not authorized to perform requested action.")
    # query = f"DELETE FROM {posts_table} WHERE id = %s;"
    # conn = get_connection()
    # if conn is None:
    #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail="DB connection failed")
    
    # cursor = conn.cursor()
    # try:
    #     cursor.execute(query, (str(id),))
    #     conn.commit()
    #     del_post = cursor.fetchone()
    #     print(f"PostCreate deleted: {del_post}")
    # except Exception as e:
    #     print(f"an error occurred")
    #     conn.rollback() 
    #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    # finally:
    #     cursor.close()
    #     conn.close()

    deleted_post.delete(synchronize_session=False)
    db.commit()
 
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}", response_model=Post) 
def update_post(id: int, post: PostCreate, db: Session = Depends(get_db), current_user: schemas.TokenData = Depends(oauth2.get_current_user)):

    updated_post_query = db.query(models.Posts).filter(models.Posts.id == id)
    # updated_post = updated_post_query.first()
    updating_post = updated_post_query.first()

    if updating_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    if updating_post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, details="Not authorized to perform requested action.")
    # post = post.dict()
    # title = post["title"]
    # content = post["content"]
    # published = None

    # if post["published"] != None:
    #     published = post["published"]
    #     query = f"""
    #                 UPDATE {posts_table} 
    #                 SET title = %s,
    #                 content = %s,
    #                 published = %s
    #                 WHERE id = %s;
    #             """
    # else:
    #     query = f"""
    #                 UPDATE {posts_table} 
    #                 SET title = %s,
    #                 content = %s,
    #                 WHERE id = %s;
    #             """
        
    # conn = get_connection()
    # if conn is None:
    #     raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail="DB connection failed")

    # cursor = conn.cursor()
    # try:
    #     if published != None:
    #         print("published is not None")
    #         cursor.execute(query, (title, content, published, str(id),))
    #         conn.commit()
    #     else:
    #         print("published is None")
    #         cursor.execute(query, (title, content,str(id),))
    #         # updated_post = post.dict()
    #         conn.commit()
        
    # except Exception as e:
    #     conn.rollback()
    #     raise HTTPException(status. HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    # finally:
    #     cursor.close()
    #     conn.close()


    updated_post_query.update(post.dict(), synchronize_session=False)
    db.commit()
    
    return updated_post_query.first() 
