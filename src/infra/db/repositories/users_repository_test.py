import pytest
from sqlalchemy import text

from src.infra.db.repositories.users_repository import UsersRepository
from src.infra.db.settings.conection import DBConnectionHandler


@pytest.fixture
def db_tools():
    """Prepara a conexão antes do teste e fecha depois."""

    handler = DBConnectionHandler()
    connection = handler.get_engine().connect()

    # Pausa a fixture e entrega as ferramentas para o teste usar
    yield handler, connection

    # TEARDOWN (Depois que o teste acaba)
    connection.close()


@pytest.mark.skip(reason="Sensive Test")
def test_insert_user(db_tools):
    """Test the insert_user method of UsersRepository.
    Não é um teste unitário, pois depende de uma conexão real com o banco de dados."""
    handler, connection = db_tools

    try:
        mocked_first_name = "John"
        mocked_last_name = "Doe"
        mocked_age = 30

        users_repository = UsersRepository(handler)
        users_repository.insert_user(mocked_first_name, mocked_last_name, mocked_age)

    except Exception as e:
        print(f"Error inserting user: {str(e)}")

    query = f"""SELECT * FROM users
            WHERE first_name = '{mocked_first_name}'
            AND last_name = '{mocked_last_name}'
            AND age = {mocked_age}"""

    response = connection.execute(text(query))
    registry = response.fetchall()[0]

    assert registry.first_name == mocked_first_name
    assert registry.last_name == mocked_last_name
    assert registry.age == mocked_age

    query_delete = f"""DELETE FROM users
                       WHERE id = {registry.id}"""

    connection.execute(text(query_delete))
    connection.commit()
    connection.close()


@pytest.mark.skip(reason="Sensive Test")
def test_select_user(db_tools):
    handler, connection = db_tools

    mocked_first_name = "first_2"
    mocked_last_name = "last_2"
    mocked_age = 51

    query = f"""INSERT INTO users(first_name, last_name, age)
    VALUES ('{mocked_first_name}', '{mocked_last_name}', {mocked_age})"""

    connection.execute(text(query))
    connection.commit()

    try:
        users_repository = UsersRepository(handler)
        users = users_repository.select_user(mocked_first_name)
    except Exception as e:
        print(f"Error selecting user: {str(e)}")

    assert len(users) > 0
    assert users[0] is not None
    assert users[0].first_name == mocked_first_name
    assert users[0].last_name == mocked_last_name
    assert users[0].age == mocked_age

    query_delete = f"""DELETE FROM users
                       WHERE id = {users[0].id}"""

    connection.execute(text(query_delete))
    connection.commit()
    connection.close()
