from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
class ItemCreate(BaseModel):
    name: str = Field(min_length=2, max_length=30)
    price: float = Field(gt=0)
    quantity: int = Field(default=1, ge=0)


class ItemResponse(ItemCreate):
    id: int


itens: list[ItemResponse] = []


@app.post("/items", status_code=201)
async def create_item(item: ItemCreate) -> ItemResponse:
    new_id = len(itens) + 1

    new_item = ItemResponse(id=new_id, **item.model_dump())
    itens.append(new_item)
    return new_item


@app.get("/items", status_code=200)
async def response_item() -> list[ItemResponse]:
    return itens