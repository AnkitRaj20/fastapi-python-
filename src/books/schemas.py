from typing import Optional
from pydantic import BaseModel

class BookModel(BaseModel):
    name: str
    author:str
    genre:str
    publish_year:int
    price:Optional[float]=200
