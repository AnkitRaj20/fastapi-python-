from src.utils.exception import NotFoundException
from sqlalchemy import desc
from src.books.models import BookModel
from sqlmodel import select
from src.books.schemas import CreateBookModel
from sqlmodel.ext.asyncio.session import AsyncSession
import uuid

class BookService:

    async def _get_book_or_raise(self, book_id:uuid.UUID, session:AsyncSession):
        statement = select(BookModel).where(BookModel.uid == book_id)
        result = await session.exec(statement)
        book = result.first()

        if book is None:
            raise NotFoundException("Book not found")

        return book


    async def get_all_books(self, session: AsyncSession):
        statement = select(BookModel).order_by(desc(BookModel.created_at))
        result = await session.exec(statement)
        return result.all()


    async def getBookById(self, book_id:uuid.UUID, session:AsyncSession):
        return await self._get_book_or_raise(book_id,session)


    async def create_book(self, bookData:CreateBookModel, session:AsyncSession):
        # ? model_dump() converts the Pydantic model into a Python dictionary.
        bookDataDict = bookData.model_dump()
        # * The ** operator unpacks the dictionary into keyword arguments.
        newBook = BookModel(**bookDataDict)

        try:
            session.add(newBook)
            await session.commit()
            await session.refresh(newBook)
            return newBook
        except:
            await session.rollback()
            raise

    async def update_book(self, book_id:uuid.UUID, bookData:CreateBookModel, session:AsyncSession):
        existingBook = await self._get_book_or_raise(book_id,session)
        update_data = bookData.model_dump()

        for field, value in update_data.items():
            setattr(existingBook, field, value)

        try:
            await session.commit()
            await session.refresh(existingBook)
            return existingBook
        except:
            await session.rollback()
            raise

    async def delete_book(self, book_id:uuid.UUID, session:AsyncSession):
        existing_book = await self._get_book_or_raise(book_id,session)

        try:
            await session.delete(existing_book)
            await session.commit()
            return
        except:
            await session.rollback()
            raise


