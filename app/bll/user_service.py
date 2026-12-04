from app.bll.exceptions import UserAlreadyExists, UserNotFound
from app.dal.models import User
from app.dal.user_repository import UserRepository


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, email: str, name: str) -> User:
        email = email.strip().lower()
        if self.repository.get_by_email(email):
            raise UserAlreadyExists(email)
        return self.repository.add(email=email, name=name.strip())

    def get(self, user_id: int) -> User:
        user = self.repository.get_by_id(user_id)
        if user is None:
            raise UserNotFound(user_id)
        return user
