from db.config.engine import EngineDB
from sqlalchemy import text

class BaseService:

    def __init__(self, user: str = None, password: str = None):
        self.session = EngineDB().get_engine()

    async def truncate_tables(self):
        async with self.session as s:
            await s.execute(text('TRUNCATE TABLE student CASCADE;'))

    async def insert_data(self, table_name: str, data: list[dict], conflict_condition: str = None):
        if not data:
            return
        
        async with self.session as s:
            # Получаем колонки из первой записи
            columns = ', '.join(data[0].keys())
            
            # Создаём плейсхолдеры для всех записей
            all_placeholders = []
            params = {}
            
            for i, record in enumerate(data):
                record_placeholders = []
                for key in record.keys():
                    param_name = f"{key}_{i}"
                    record_placeholders.append(f":{param_name}")
                    params[param_name] = record[key]
                all_placeholders.append(f"({', '.join(record_placeholders)})")
            
            values_clause = ', '.join(all_placeholders)
            
            # Формируем запрос
            query = f"""
                INSERT INTO {table_name} ({columns})
                VALUES {values_clause}
                {conflict_condition if conflict_condition else ''};
            """
            
            await s.execute(text(query), params)
            await s.commit()
