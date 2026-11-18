from fastapi import HTTPException, Path, APIRouter
from typing import Annotated
from app.schemas.games import CreateGame, ResponseGames


router = APIRouter(prefix="/games", tags=["games"])

games: list[ResponseGames] = []
GameId = Annotated[int, Path(gt=0, le=500)]
contador: int = 0

@router.get("/")
async def response_games() -> list[ResponseGames]:
    return games

@router.post("/", status_code=201)
async def create_game(new_game: CreateGame) -> ResponseGames:
    global contador
    new_id = contador + 1
    new_game = ResponseGames(id=new_id, **new_game.model_dump())
    games.append(new_game)
    contador += 1
    return new_game


@router.get("/{game_id}/", status_code=200)
async def response_one_game(game_id: gameId) -> ResponseGames:
    for game in games:
        if game.id == game_id:
            return game
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")


@router.put("/{game_id}/", status_code=200)
async def update_game(game_id: gameId, new_game: CreateGame) -> ResponseGames:
    for position, game in enumerate(games):
        if game.id == game_id:
            updated_game = ResponseGames(id=game.id, **new_game.model_dump())
            games[position] = updated_game
            return updated_game
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")


@router.delete("/{game_id}/", status_code=204)
async def delete_game(game_id: gameId):
    for position, game in enumerate(games):
        if game.id == game_id:
            del games[position]
            return
    raise HTTPException(status_code=404, detail="it was not possible to find the specific game, there is no exist.")