from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from random import randrange
import mysql.connector 
from mysql.connector import Error
from app.database import engine, get_db
from app.models import Base, Posts, Users
from .routers import post, user, auth, vote
from .config import settings
from fastapi.middleware.cors import CORSMiddleware

# Base.metadata.drop_all(bind=engine) 
Base.metadata.create_all(bind=engine)



def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="sungee",
            password="02122020nk*s!",
            database="fastapi"
        )
        return connection
    except Error as e:
        print("Error while connecting to MySQL", e)
        return None

origins = ["*"]
    
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router) 


@app.get("/")
def index():
    return {"message": "Hello world!"}
#path operation 
      #method #path



