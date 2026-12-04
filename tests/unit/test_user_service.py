from unittest.mock import Mock

import pytest

from app.bll.exceptions import UserAlreadyExists, UserNotFound
from app.bll.user_service import UserService


def test_register_normalizes_input():
    repo = Mock()
    repo.get_by_email.return_value = None

    UserService(repo).register("  Ivan@Mail.com ", " Ivan ")

    repo.add.assert_called_once_with(email="ivan@mail.com", name="Ivan")


def test_register_duplicate_fails():
    repo = Mock()
    repo.get_by_email.return_value = object()

    with pytest.raises(UserAlreadyExists):
        UserService(repo).register("ivan@mail.com", "Ivan")

    repo.add.assert_not_called()


def test_get_missing_user_fails():
    repo = Mock()
    repo.get_by_id.return_value = None

    with pytest.raises(UserNotFound):
        UserService(repo).get(1)
