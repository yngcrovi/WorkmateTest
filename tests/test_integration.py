import pytest
from unittest.mock import patch, AsyncMock


class TestIntegration:
    """Интеграционные тесты с моками"""
    
    @pytest.mark.asyncio
    async def test_full_workflow_with_mocks(self):
        """Тест полного рабочего процесса с моками"""
        from file import process_file
        
        # Создаём моки для сервисов
        mock_student_service = AsyncMock()
        mock_student_service.insert_data.return_value = [
            {'id': 'id1', 'fio': 'Иванов Иван'},
            {'id': 'id2', 'fio': 'Петров Петр'},
        ]
        
        mock_coffee_service = AsyncMock()
        
        # Создаём тестовый CSV через временный файл
        import tempfile
        import csv
        
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8')
        writer = csv.DictWriter(temp_file, fieldnames=['student', 'coffee_spent', 'date'])
        writer.writeheader()
        writer.writerow({'student': 'Иванов Иван', 'coffee_spent': '250.50', 'date': '2024-06-01'})
        writer.writerow({'student': 'Петров Петр', 'coffee_spent': '180.00', 'date': '2024-06-01'})
        temp_file.close()
        
        with patch('file.StudentService', return_value=mock_student_service):
            with patch('file.CoffeeSpentService', return_value=mock_coffee_service):
                await process_file(temp_file.name)
                
                # Проверяем вызовы
                mock_student_service.insert_data.assert_called_once()
                mock_coffee_service.insert_data.assert_called_once()
        
        import os
        os.unlink(temp_file.name)


def test_import_all():
    """Проверка импорта всех модулей"""
    import db.service.student
    import db.service.coffee_spent
    import file
    import main
    
    assert db.service.student.StudentService is not None
    assert db.service.coffee_spent.CoffeeSpentService is not None
    assert hasattr(file, 'process_file')
    assert hasattr(main, 'main_async')