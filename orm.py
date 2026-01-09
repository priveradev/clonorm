from utils.loader import ModelLoader
from drivers.db_sqlite import SQLITEDriver


class Database:
    supported_dirvers = {
            'sqlite': SQLITEDriver
        }

    def __init__(self, model_definition_file:str, format:str):
        self.info = ModelLoader(model_definition_file, format=format)
        self.driver_class = self.__get_database_driver()

    async def __assert_database(self):
        database_exist = await self.driver_class._assert_database()
        if not database_exist:
            raise Exception('database dont exists')

    def __get_database_driver(self):
        driver_name = self.info.datasource['provider']
        driver_class = self.supported_dirvers.get(driver_name, None)
        if not driver_class:
            raise ValueError(f'database provider {driver_name} not supported')
        else:
            return driver_class



class ORM:
    async def find(self):
        ...

    async def find_many(self):
        ...

    async def create(self):
        ...

    async def update(self):
        ...

    async def delete(self):
        ...

    async def _execute(self):
        ...

    async def _assert_table(self):
        ...
