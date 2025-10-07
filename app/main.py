from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Portfolio Service", version="1.0.0")

class Item(BaseModel):
    name: str
    description: str = ""

DB: Dict[str, dict] = {}

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.post("/items/{item_id}")
def create_item(item_id: str, item: Item):
    DB[item_id] = item.dict()
    return {"id": item_id, **DB[item_id]}

@app.get("/items/{item_id}")
def get_item(item_id: str):
    if item_id not in DB:
        return {"error": "not found"}
    return {"id": item_id, **DB[item_id]}
