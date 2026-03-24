from sqlalchemy import text
from db.service.base import BaseService

class StudentService(BaseService):
    table_name: str = 'student'


    async def get_pk(self, fio: set[str] | list[str]) -> dict:
        async with self.session as s:
            result = await s.execute(
                text(f"""
                    SELECT id, fio
                    FROM {self.table_name}
                    WHERE fio in ('{"','".join(fio)}');
                """)
            )

            return result.mappings().all()

    async def insert_data(self, data: dict | list[dict]) -> None:
        await super().insert_data(self.table_name, data, 'ON CONFLICT (fio) DO NOTHING')
        list_fio: set[str] = lambda data: set(el['fio'] for el in data)
        return await self.get_pk(list_fio(data))
