import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.dal.database import Base, get_session
from app.main import app


@pytest.fixture
def client():
    # Отдельная база в памяти для каждого теста
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, expire_on_commit=False)

    def override_session():
        with session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = override_session
    # Без with: lifespan не запускается и рабочая база не создаётся
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()
