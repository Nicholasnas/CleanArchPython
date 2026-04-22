from src.infra.db.entities.users import Users


class UsersRepository:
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

    def select_user(self, first_name: int) -> any:
        with self.connection_handler as db:
            try:
                users = (
                    db.session.query(Users).filter(Users.first_name == first_name).all()
                )
                return users
            except Exception as exception:
                db.session.rollback()
                raise exception
