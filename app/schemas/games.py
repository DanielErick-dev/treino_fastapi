from pydantic import BaseModel, Field


class CreateGame(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: float = Field(gt=0)
    inventory: int = Field(ge=0, default=0)


class ResponseGames(CreateGame):
    id: int