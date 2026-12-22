
from src.constant.book import BOOKS
from fastapi import APIRouter, status


# import
from src.books.schemas import BookModel
from src.utils.response import ApiResponse
from src.utils.exception import NotFoundException

bookRouter = APIRouter()

@bookRouter.post("/")
async def create_book(book:BookModel)-> dict:
    BOOKS.append(book)
    return ApiResponse("Book created",book,status.HTTP_201_CREATED)

@bookRouter.get("/")
async def get_all_book()->dict:
    return ApiResponse("Book found",BOOKS)

@bookRouter.get("/{id}")
async def get_book_by_id(id:int) -> BookModel:
    for book in BOOKS:
        if book.get("id") == id:
            return ApiResponse(
                "Book found",
                book
            )

    raise NotFoundException("Book not found")

@bookRouter.put("/{id}")
async def update_book(id:int, updatedBook:BookModel):
    for index, book in enumerate(BOOKS):
        if book.get("id") == id:
            BOOKS[index] = updatedBook
            return ApiResponse("Book updated",updatedBook)

    raise NotFoundException("Book not found")

@bookRouter.delete("/{id}")
async def delete_book(id:int):
    for index,book in enumerate(BOOKS):
        if book.get("id") == id:
            deletedBook= BOOKS.pop(index)
            return ApiResponse("Book deleted",deletedBook)
    
    raise NotFoundException("Book not found")