# main.py
from fastapi import FastAPI
from auth import auth_router
from books import book_router
from borrow import borrow_router

app = FastAPI(title="Library Management API")

app.include_router(auth_router, prefix="/auth")
app.include_router(book_router, prefix="/books")
app.include_router(borrow_router, prefix="/borrow")