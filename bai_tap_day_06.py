# Bài 1:
from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int

# Bài 2:
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int


class BookResponse(BookCreate):
    id: int


app = FastAPI()

books_db = []
book_counter = {"id": 1}


@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    current_id = book_counter["id"]
    new_book = {
        "id": current_id,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "pages": book.pages,
    }
    books_db.append(new_book)
    book_counter["id"] += 1
    return new_book


@app.get("/books/{id}", response_model=BookResponse)
def get_book(id: int):
    for book in books_db:
        if book["id"] == id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")