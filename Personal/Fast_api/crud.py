from fastapi import FastAPI, status
from pydantic import BaseModel
from fastapi.exceptions import HTTPException

books = [
    {"id": 1, "title": "The Alchemist", "Author": "Paulo coelho"},
    {"id": 2, "title": "God of small things", "Author": "Arundhati roy"},
]

app = FastAPI()


@app.get("/book")
def get_book():
    return books


@app.get("/book/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


class Book(BaseModel):
    id: int
    name: str
    author: str


@app.post("/book")
def create_book(book: Book):
    new_book = book.model_dump()
    books.append(new_book)
    return {"id": book.id, "name": book.name, "author": book.author}


class BookUpdate(BaseModel):
    name: str
    Author: str


@app.put("/book/{book_id}")
def update_book(book_id: int, book_update: BookUpdate):
    for book in books:
        if book["id"] == book_id:
            book["name"] = book_update.name
            book["Author"] = book_update.Author
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
