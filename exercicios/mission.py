from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field
from typing import Annotated


app = FastAPI()

class CreateMission(BaseModel):
    title: str = Field(min_length=5, max_length=50)
    reward: float = Field(gt=0)
    difficulty: int = Field(default=1, ge=1, le=5)


class ResponseMission(CreateMission):
    id: int


missions: list[ResponseMission] = []
MissionId = Annotated[int, Path(ge=1, le=1000)]

@app.post("/missions", status_code=201)
async def create_mission(mission: CreateMission) -> ResponseMission:
    new_id = len(missions) + 1

    new_mission = ResponseMission(id=new_id, **mission.model_dump())
    missions.append(new_mission)
    return new_mission


@app.get("/missions", status_code=200)
async def response_mission() -> list[ResponseMission]:
    return missions


@app.get("/missions/{mission_id}", status_code=200)
async def response_one_mission(mission_id: MissionId) -> ResponseMission:
    for mission in missions:
        if mission.id == mission_id:
            return mission
     
    raise HTTPException(status_code=404, detail='Mission not Found')


@app.put("/missions/{mission_id}", status_code=200)
async def update_mission(mission_id: MissionId, new_item: CreateMission) -> ResponseMission:
    for position, mission in enumerate(missions):
        if mission.id == mission_id:
            updated_mission = ResponseMission(id=mission.id, **new_item.model_dump())
            missions[position] = updated_mission
            return updated_mission
    raise HTTPException(status_code=404, detail="it was not possible find the mission")


@app.delete("/missions/{mission_id}", status_code=204)
async def delete_mission(mission_id: MissionId):
    for position, mission in enumerate(missions):
        if mission.id == mission_id:
            del missions[position]
            return
    raise HTTPException(status_code=404, detail="it was not possible delete the mission, mission not found")