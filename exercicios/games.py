from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field
from typing import Annotated

app = FastAPI()


class CreateGame(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: float = Field(gt=0)
    inventory: int = Field(ge=0, default=0)


class ResponseGames(CreateGame):
    id: int


games: list[ResponseGames] = []
gameId = Annotated[int, Path(gt=0, le=500)]
contador: int = 0

@app.get("/games/", status_code=200)
async def response_games() -> list[ResponseGames]:
    return games


@app.post("/games/", status_code=201)
async def create_game(new_game: CreateGame) -> ResponseGames:
    global contador
    new_id = contador + 1
    new_game = ResponseGames(id=new_id, **new_game.model_dump())
    games.append(new_game)
    contador += 1
    return new_game


@app.get("/games/{game_id}/", status_code=200)
async def response_one_game(game_id: gameId) -> ResponseGames:
    for game in games:
        if game.id == game_id:
            return game
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")


@app.put("/games/{game_id}/", status_code=200)
async def update_game(game_id: gameId, new_game: CreateGame) -> ResponseGames:
    for position, game in enumerate(games):
        if game.id == game_id:
            updated_game = ResponseGames(id=game.id, **new_game.model_dump())
            games[position] = updated_game
            return updated_game
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")


@app.delete("/games/{game_id}/", status_code=204)
async def delete_game(game_id: gameId):
    for position, game in enumerate(games):
        if game.id == game_id:
            del games[position]
            return
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")