from db.config.engine import EngineDB
from sqlalchemy import text
from db.service.base import BaseService
from db.service import StudentService

class CoffeeSpentService(BaseService):
    table_name: str = 'coffee_spent'

    async def insert_data(self, data: dict | list[dict]) -> None:
        await super().insert_data(self.table_name, data)

    async def calculate_mediana(self):
        async with self.session as s:
            sql: str = None
            with open('sql/median_coffee.sql', 'r') as f:
                sql: str = f.read()
            result = await s.execute(text(sql))
            return result.fetchall()
