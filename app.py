from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import HTMLResponse
from fastapi import Response, status

import books_dal

app = FastAPI()
books_dal.create_table_books()


class Book(BaseModel):
    title: str
    author: str
    language: Optional[str] = None
    price: float
    published_year: Optional[int] = None

# GET ALL
@app.get("/books")
def get_books():
    return books_dal.get_all_books()

# GET BOOK BY ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    book = books_dal.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    else:
        return book

# ADD BOOK
@app.post("/books")
def add_book(new_book: Book):
    return books_dal.insert_book(new_book.title, new_book.author, new_book.language, new_book.price, new_book.published_year)

# UPDATE BOOK
@app.put("/books/{book_id}")
def update_book(book_id: int, update_book: Book):
    book = books_dal.update_book(book_id, update_book.title, update_book.author, update_book.language, update_book.price, update_book.published_year)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    else:
        return book

# DELETE BOOK
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    dal = books_dal.delete_book(book_id)
    if not dal:
        raise HTTPException(status_code=404, detail="Book not found so the deletion failed")
    else:
        return dal

# RESET TABLE
@app.delete("/tables/books")
def reset_table():
    books_dal.recreate_table_books()
    return {"message": "Table reset"}



