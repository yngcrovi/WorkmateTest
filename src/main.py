from argparse import ArgumentParser
import asyncio
from file import process_file
from db.service import CoffeeSpentService
from tabulate import tabulate


async def main_async():
    parser = ArgumentParser()
    parser.add_argument('--file', type=str, nargs='+', dest='file')
    parser.add_argument('--report', dest='report')

    args = parser.parse_args()

    if args.file: 
        for file in args.file:
            print('Обрабатываю файл ', file)
            await process_file(file)
    
    if args.report:
        print(f'Отчёт {args.report}:')
        coffee_spent_service = CoffeeSpentService()
        data = await coffee_spent_service.calculate_mediana()
        title: str = args.report.replace('-', '_')
        print(tabulate(data, headers=['student', title], tablefmt='grid'))
        await coffee_spent_service.truncate_tables()
    else:
        print('Данных для формирования отчёта не было! Используйте флаг --file!')


def main():

    asyncio.run(main_async())


if __name__ == "__main__":
    main()