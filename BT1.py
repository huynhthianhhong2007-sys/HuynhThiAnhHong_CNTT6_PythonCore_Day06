from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

library = {
    "ten_thu_vien": "Thư viện Rikkei",
    "dia_chi": "123 Nguyễn Văn Cừ, Hà Nội",
    "gio_mo_cua": "08:00 - 21:00"
}

@app.get("/api/v1/library-info")
def get_library_info():
    return library

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int