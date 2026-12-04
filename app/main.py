from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.users import router as users_router
from app.dal.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Для учебного проекта. В рабочем используйте миграции Alembic.
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Layered FastAPI", lifespan=lifespan)
app.include_router(users_router)
