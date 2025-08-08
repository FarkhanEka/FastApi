from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Struktur data untuk item
class Item(BaseModel):
    id: int
    name: str
    description: str = None

# Simpan data di dalam memori (list)
data_list: List[Item] = []

# Endpoint untuk menambahkan data
@app.post("/items/")
def add_item(item: Item):
    data_list.append(item)
    return {"message": "Item added successfully", "item": item}

# Endpoint untuk menampilkan semua data
@app.get("/items/")
def get_items():
    return data_list
