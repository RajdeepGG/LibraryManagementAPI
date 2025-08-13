# borrow.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")
borrow_router = APIRouter()

from books import books

borrow_records = []

@borrow_router.post("/borrow")
def borrow_book(book_id: int, member: str, token: str = Depends(oauth2_scheme)):
    for book in books:
        if book.id == book_id:
            book.stock -= 1  # No check if stock is already 0
            borrow_records.append({"book_id": book_id, "member": member, "borrowed_on": datetime.utcnow()})
            return {"message": "Book borrowed"}
    raise HTTPException(status_code=404, detail="Book not found")

@borrow_router.post("/return")
def return_book(book_id: int, member: str, return_date: str, token: str = Depends(oauth2_scheme)):
    for record in borrow_records:
        if record["book_id"] == book_id and record["member"] == member:
            for book in books:
                if book.id == book_id:
                    book.stock += 1
            return {"message": "Book returned"}
    raise HTTPException(status_code=404, detail="Record not found")