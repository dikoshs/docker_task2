from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import UserServiceDep
from app.api.schemas import UserCreate, UserRead
from app.bll.exceptions import UserAlreadyExists, UserNotFound

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(data: UserCreate, service: UserServiceDep):
    try:
        return service.register(data.email, data.name)
    except UserAlreadyExists:
        raise HTTPException(status_code=409, detail="User already exists") from None


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, service: UserServiceDep):
    try:
        return service.get(user_id)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="User not found") from None
