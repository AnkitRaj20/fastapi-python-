
from typing import Optional
from fastapi import FastAPI, Header
from contextlib import asynccontextmanager

from src.books.routes import bookRouter
from src.db.main import init_db

@asynccontextmanager
async def lifeSpan(app:FastAPI):
    print("Application started")
    await init_db()
    yield
    print("Application shutdown")

version="v1"

app = FastAPI(
    title="Bookly",
    description="A simple API for managing books",
    version=version,
    lifespan=lifeSpan
)

app.include_router(bookRouter,prefix=f"/api/{version}/books", tags=["Books"])



# Coroutine function-> async def is a coroutine function.

@app.get("/")
async def read_root():
    return {"message": "Hello World"}

@app.get("/greet/{name}")
async def greet_user(name:str) -> dict:
    return {"message":f"Hello {name}"}

@app.get("/intro/{name}")
async def intro(name:str,age:int) -> dict:
    return {"message":f"Hello my name is {name} and my age is {age}"}

@app.get("/intro_optional/{name}")
async def intro_optional(name:str,age:Optional[int]=20) -> dict:
    return {"message":f"Hello my name is {name} and my age is {age}"}


@app.get("/get-headers")
async def get_header(accept:str=Header(None), content_type:str=Header(None),x_user_id:Optional[str]=Header(None),user_agent:str=Header(None), accept_encoding:str=Header(None), connection:str=Header(None), host:str=Header(None), upgrade_insecure_requests:str=Header(None), sec_fetch_dest:str=Header(None), sec_fetch_mode:str=Header(None), sec_fetch_site:str=Header(None)):
    request_header = {}
    request_header["accept"]=accept
    request_header["content_type"]=content_type
    request_header["x_user_id"]=x_user_id
    request_header["user_agent"]=user_agent
    request_header["accept_encoding"]=accept_encoding
    request_header["connection"]=connection
    request_header["host"]=host
    request_header["upgrade_insecure_requests"]=upgrade_insecure_requests
    request_header["sec_fetch_dest"]=sec_fetch_dest
    request_header["sec_fetch_mode"]=sec_fetch_mode
    request_header["sec_fetch_site"]=sec_fetch_site
    return request_header

