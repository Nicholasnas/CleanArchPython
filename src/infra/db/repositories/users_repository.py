from src.infra.db.entities.users import Users
from src.infra.db.settings.conection import DBConnectionHandler


class UsersRepository:
    def __init__(self, connection_handler):
        self.connection_handler = connection_handler

    @classmethod
    def insert_user(cls, first_name: str, last_name: str, age: int) -> None:
        with DBConnectionHandler() as db:
            try:
                new_user = Users(first_name=first_name, last_name=last_name, age=age)
                db.session.add(new_user)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                raise Exception(f"Error inserting user: {str(e)}")
