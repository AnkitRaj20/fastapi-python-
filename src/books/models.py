from sqlmodel import SQLModel, Field, Column
import uuid
from datetime import datetime
import sqlalchemy.dialects.postgresql as pg

#! This class represents an actual database table, not just a data-validation schema.
#* Without table=True, SQLModel treats the class as a regular data model rather than a database table model.
class BookModel(SQLModel, table=True):
    __tablename__ = "books"

    #? sa_column allows you to provide a complete SQLAlchemy column definition instead of relying on SQLModel's automatic column configuration.
    #* This is useful when you need PostgreSQL-specific column types or advanced SQLAlchemy options.
    uid : uuid.UUID = Field(
        sa_column= Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4        
        )
    )
    name: str 
    author:str
    genre:str
    publish_year:int
    price:float 
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))


    def __repr__(self):
        return f"<Book {self.name}>"