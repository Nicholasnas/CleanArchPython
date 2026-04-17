from sqlalchemy import create_engine


class DBConnectionHandler:
    def __init__(self):
        self.__connection_string = (
            "mysql+pymysql://root:Nicho#123@localhost:3306/clean_database"
        )

        self.__engine = self.__create_dabase_engine()

    def __create_dabase_engine(self):
        engine = create_engine(self.__connection_string)
        return engine

    def get_engine(self):
        return self.__engine
