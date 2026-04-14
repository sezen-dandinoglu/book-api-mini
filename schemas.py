from pydantic import BaseModel, ConfigDict

class BookCreate(BaseModel):
    id: int
    title: str
    author: str
    type: str
    year: int

class BookUpdate(BaseModel):
    title: str
    author: str
    type: str
    year: int    

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    type: str
    year: int

    model_config = ConfigDict(from_attributes=True)