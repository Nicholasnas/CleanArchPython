import pytest

from .conection import DBConnectionHandler


# teste para verificar se a conexão com o banco de dados é criada corretamente
# esse teste é sensível, pois depende de uma conexão real com o banco de dados, por isso está marcado como skip
@pytest.mark.skip(reason="Sensive Test")
def test_create_database_engine():
    db_connection_handler = DBConnectionHandler()
    engine = db_connection_handler.get_engine()

    assert engine is not None
