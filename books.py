# books.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from typing import List

book_router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

class Book(BaseModel):
    id: int
    title: str
    author: str
    stock: int

books = []

@book_router.post("/", response_model=Book)
def add_book(book: Book, token: str = Depends(oauth2_scheme)):
    books.append(book)  # No duplicate check
    return book

@book_router.get("/", response_model=List[Book])
def list_books(token: str = Depends(oauth2_scheme)):
    return books