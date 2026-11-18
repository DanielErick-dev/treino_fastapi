from typing import Annotated

from fastapi import APIRouter, HTTPException, Path

from app.schemas.missions import CreateMission, ResponseMission

router = APIRouter(prefix="/missions", tags=["missions"])

missions: list[ResponseMission] = []
MissionId = Annotated[int, Path(ge=1, le=1000)]
contador: int = 0


@router.post("/", status_code=201)
async def create_mission(mission: CreateMission) -> ResponseMission:
    global contador
    contador += 1

    new_mission = ResponseMission(id=contador, **mission.model_dump())
    missions.append(new_mission)
    return new_mission


@router.get("/", status_code=200)
async def response_mission() -> list[ResponseMission]:
    return missions


@router.get("/{mission_id}", status_code=200)
async def response_one_mission(mission_id: MissionId) -> ResponseMission:
    for mission in missions:
        if mission.id == mission_id:
            return mission
    raise HTTPException(status_code=404, detail="Mission not found")


@router.put("/{mission_id}", status_code=200)
async def update_mission(mission_id: MissionId, new_item: CreateMission) -> ResponseMission:
    for position, mission in enumerate(missions):
        if mission.id == mission_id:
            updated_mission = ResponseMission(id=mission.id, **new_item.model_dump())
            missions[position] = updated_mission
            return updated_mission
    raise HTTPException(status_code=404, detail="Mission not found")


@router.delete("/{mission_id}", status_code=204)
async def delete_mission(mission_id: MissionId):
    for position, mission in enumerate(missions):
        if mission.id == mission_id:
            del missions[position]
            return
    raise HTTPException(status_code=404, detail="Mission not found")
