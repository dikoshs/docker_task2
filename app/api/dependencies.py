from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.bll.user_service import UserService
from app.dal.database import get_session
from app.dal.user_repository import UserRepository


def get_user_service(session: Annotated[Session, Depends(get_session)]) -> UserService:
    return UserService(UserRepository(session))


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
