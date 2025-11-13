from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel

class NewBook(BaseModel):
    title: str
    author: str


app = FastAPI()

books = [
    {
        "id":1,
        "титле":"Я крч хз что за фигня",
        "author":"Я"
    },
    {
        "id": 2,
        "титле": "Война и Мир",
        "author": "Лев Толсой"
    }
]


@app.get(
    "/books",
    tags=["Книги"],
    summary="Получение всех книг"

)
def read_boobs():
    return books

@app.get(
    "/books/{book_id}",
    tags=["Книги"],
    summary="Получение книги по id"
)
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="книга не найдена")


@app.post(
    "/books",
    tags=["Книги"],
          )
def create_book(new_book: NewBook):
    books.append({
        "id": len(books)+1,
        "title":new_book.title,
        "author":new_book.author
    })
    return {"sucsess":True, "msg":"Книга почти в системе"}



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True) # ебать, написал main::app, но это похуй, потому-что я забыл как писать комменты. ЛОЛ

'''
Просто пытаюсь писать код по видео Артёма Шумейко по курсу FastAPI
'''