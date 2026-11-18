from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI()

class PlayerCreate(BaseModel):
    name: str
    level: int

class PlayerResponse(PlayerCreate):
    id: int

players: list[PlayerResponse] = []


@app.post("/players", status_code=201)
def create_player(player: PlayerCreate) -> PlayerResponse:
    new_id: int = len(players) + 1

    new_player = PlayerResponse(id=new_id, **player.model_dump())
    players.append(new_player)
    return new_player


@app.get("/players", status_code=200)
def response_player() -> list[PlayerResponse]:
    return players