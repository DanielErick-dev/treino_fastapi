from fastapi import FastAPI

from app.routers import missions

app = FastAPI(title="Taverna API")

app.include_router(missions.router)
