from datetime import datetime
import uuid
from typing import Optional
from pydantic import BaseModel

class CreateBookModel(BaseModel):
    name: str
    author:str
    genre:str
    publish_year:int
    price:float


class GetBookModel(BaseModel):
    uid: uuid.UUID
    name: str
    author:str
    genre:str
    publish_year:int
    price:float
    created_at: datetime
    updated_at: datetime