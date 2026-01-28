from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# データモデル
class Item(BaseModel):
    id: int
    name: str
    price: float

# 仮のデータベース
items = []

# 一覧取得
@app.get("/items")
def get_items():
    return items

# 新規追加
@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

# 更新
@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for i, item in enumerate(items):
        if item.id == item_id:
            items[i] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")

# 削除
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for i, item in enumerate(items):
        if item.id == item_id:
            deleted = items.pop(i)
            return deleted
    raise HTTPException(status_code=404, detail="Item not found")