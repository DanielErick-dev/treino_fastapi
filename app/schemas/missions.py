from pydantic import BaseModel, Field


class CreateMission(BaseModel):
    title: str = Field(min_length=5, max_length=50)
    reward: float = Field(gt=0)
    difficulty: int = Field(default=1, ge=1, le=5)
    coin: int = Field(default=1, ge=1, le=2000)

class ResponseMission(CreateMission):
    id: int
