import aiosqlite


class SQLITEDriver:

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

    async def _assert_database(self):
        ...