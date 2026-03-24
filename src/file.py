from csv import DictReader
from datetime import datetime
from db.service import StudentService, CoffeeSpentService

async def process_file(file_name: str):
    with open(file_name, 'r', encoding='utf-8') as file:
        reader = DictReader(file)
        student_data: list[dict] = []
        coffee_spent_data: list[dict] = []
        for r in reader:
            fio: dict = {
                'fio': r['student'],
            }
            student_data.append(fio)
            coffee_spent_data.append({
                'price': float(r['coffee_spent']),
                'dt': datetime.strptime(r['date'], '%Y-%m-%d').date(),
                **fio
            })
        result = await StudentService().insert_data(student_data)
        for r in result:
            for i, el in enumerate(coffee_spent_data.copy()):
                if el['fio'] == r['fio']:
                    coffee_spent_data[i]['student_id'] = r['id']

        for el in coffee_spent_data:
            del el['fio']
        await CoffeeSpentService().insert_data(coffee_spent_data)
        