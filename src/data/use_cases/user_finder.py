from typing import Dict

from src.data.interfaces.users_repository import UsersRepositoryInterface
from src.domain.use_cases.user_finder import UserFinderInterface


class UserFinder(UserFinderInterface):
    def __init__(self, user_repository: UsersRepositoryInterface):
        self.__user_repository = user_repository

    def find_user_by_id(self, user_id):
        return self.user_repository.find_by_id(user_id)

    def find_user_by_first_name(self, first_name: str) -> Dict:
        return self.user_repository.find_by_first_name(first_name)
