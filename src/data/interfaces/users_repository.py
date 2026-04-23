from abc import ABC, abstractmethod
from typing import List

from src.domain.models.users import Users


class UsersRepositoryInterface(ABC):
    def __init__(self, connection_handler=None):
        self.connection_handler = connection_handler

    @abstractmethod
    def insert_user(self, first_name: str, last_name: str, age: int) -> None:
        pass

    @abstractmethod
    def select_user(self, first_name: str) -> List[Users]:
        pass
