from pydantic import BaseModel
from fastapi import FastAPI, Header, status
from typing import Optional

# import
from constant.book import BOOKS
from utils.response import ApiResponse
from utils.exception import NotFoundException

app = FastAPI()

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

class BookModel(BaseModel):
    name: str
    author:str
    genre:str
    publish_year:int
    price:Optional[float]=200

@app.post("/book")
async def create_book(book:BookModel)-> dict:
    BOOKS.append(book)
    return ApiResponse("Book created",book,status.HTTP_201_CREATED)

@app.get("/all-book")
async def get_all_book()->dict:
    return ApiResponse("Book found",BOOKS)

@app.get("/book/{id}")
async def get_book_by_id(id:int) -> BookModel:
    for book in BOOKS:
        if book.get("id") == id:
            return ApiResponse(
                "Book found",
                book
            )

    raise NotFoundException("Book not found")

@app.put("/book/{id}")
async def update_book(id:int, updatedBook:BookModel):
    for index, book in enumerate(BOOKS):
        if book.get("id") == id:
            BOOKS[index] = updatedBook
            return ApiResponse("Book updated",updatedBook)

    raise NotFoundException("Book not found")

@app.delete("/book/{id}")
async def delete_book(id:int):
    for index,book in enumerate(BOOKS):
        if book.get("id") == id:
            deletedBook= BOOKS.pop(index)
            return ApiResponse("Book deleted",deletedBook)
    
    raise NotFoundException("Book not found")