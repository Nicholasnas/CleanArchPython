from typing import List

from src.data.interfaces.users_repository import UsersRepositoryInterface
from src.domain.models.users import Users
from src.infra.db.entities.users import Users as UsersEntity


class UsersRepository(UsersRepositoryInterface):
    def __init__(self, connection_handler=None):
        self.connection_handler = connection_handler

    def insert_user(self, first_name: str, last_name: str, age: int) -> None:
        with self.connection_handler as db:
            try:
                new_user = Users(first_name=first_name, last_name=last_name, age=age)
                db.session.add(new_user)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                raise Exception(f"Error inserting user: {str(e)}")

    def select_user(self, first_name: int) -> List[Users]:
        with self.connection_handler as db:
            try:
                users = (
                    db.session.query(UsersEntity)
                    .filter(UsersEntity.first_name == first_name)
                    .all()
                )
                return users
            except Exception as exception:
                db.session.rollback()
                raise exception
