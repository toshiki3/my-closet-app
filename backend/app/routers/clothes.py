from fastapi import APIRouter
from app.models import Clothes

router = APIRouter(prefix="/clothes", tags=["clothes"])

clothes_db = []
next_id = 1

@router.get("/")
def get_clothes():
    return clothes_db

@router.post("/")
def add_clothes(item: Clothes):
    global next_id
    item.id = next_id
    next_id += 1
    clothes_db.append(item)
    return item

@router.put("/{item_id}")
def update_clothes(item_id: int, item: Clothes):
    for i, c in enumerate(clothes_db):
        if c.id == item_id:
            item.id = item_id
            clothes_db[i] = item
            return item
    return {"error": "Not found"}

@router.delete("/{item_id}")
def delete_clothes(item_id: int):
    global clothes_db
    clothes_db = [c for c in clothes_db if c.id != item_id]
    return {"message": "Deleted"}
