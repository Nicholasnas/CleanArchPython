from abc import ABC, abstractmethod
from typing import Dict


class UserFinderInterface(ABC):
    """Descreve a funcionalidade do processo de busca de usuários"""

    @abstractmethod
    def find_user_by_id(self, user_id):
        pass

    @abstractmethod
    def find_user_by_first_name(self, first_name: str) -> Dict:
        pass
