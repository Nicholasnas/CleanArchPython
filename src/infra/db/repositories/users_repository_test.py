from src.infra.db.repositories.users_repository import UsersRepository


def test_insert_user():
    try:
        mocked_first_name = "John"
        mocked_last_name = "Doe"
        mocked_age = 30

        user_repository = UsersRepository()
        user_repository.insert_user(
            first_name=mocked_first_name, last_name=mocked_last_name, age=mocked_age
        )

        print("User inserted successfully.")
    except Exception as e:
        print(f"Error inserting user: {str(e)}")
