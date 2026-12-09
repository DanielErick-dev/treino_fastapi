import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers import missions as missions_router
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session

from app import main
from app.models import table_registry

from contextlib import contextmanager
from datetime import datetime


@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_missions():
    missions_router.missions.clear()
    missions_router.contador = 0
    yield


@pytest.fixture
def session():
    engine = create_engine('sqlite:///:memory:')
    table_registry.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    table_registry.metadata.drop_all(engine)
    engine.dispose()


@contextmanager
def _mock_db_time(*, model, time=datetime(2024, 1, 1)):

    def fake_time_hook(mapper, connection, target):
        if hasattr(target, 'create_at'):
            target.create_at = time

    event.listen(model, 'before_insert', fake_time_hook)

    yield time

    event.remove(model, 'before_insert', fake_time_hook)
