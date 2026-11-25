import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers import missions as missions_router

@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def limpar_missoes():
    missions_router.missions.clear()
    missions_router.contador = 0
    yield