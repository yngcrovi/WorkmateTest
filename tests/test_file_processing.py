import pytest
import tempfile
import csv
import sys
from pathlib import Path
from unittest.mock import patch, AsyncMock, MagicMock

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


class TestFileProcessing:
    """Тесты для file.py с моками"""
    
    @pytest.fixture
    def create_temp_csv(self):
        """Создаёт временный CSV файл"""
        files = []
        
        def _create(data):
            temp_file = tempfile.NamedTemporaryFile(
                mode='w', suffix='.csv', delete=False, encoding='utf-8'
            )
            writer = csv.DictWriter(temp_file, fieldnames=['student', 'coffee_spent', 'date'])
            writer.writeheader()
            writer.writerows(data)
            temp_file.close()
            files.append(temp_file.name)
            return temp_file.name
        
        yield _create
        
        for file_path in files:
            import os
            if os.path.exists(file_path):
                os.unlink(file_path)
    
    @pytest.mark.asyncio
    async def test_process_file_with_mocks(self, create_temp_csv):
        """Тест обработки файла с моками"""
        from file import process_file
        
        # Создаём тестовый CSV
        csv_data = [
            {'student': 'Иванов Иван', 'coffee_spent': '250.50', 'date': '2024-06-01'},
        ]
        file_path = create_temp_csv(csv_data)
        
        # Создаём моки для сервисов
        mock_student_instance = AsyncMock()
        mock_student_instance.insert_data.return_value = [
            {'id': 'test-id-123', 'fio': 'Иванов Иван'}
        ]
        
        mock_coffee_instance = AsyncMock()
        
        # Мокаем создание сервисов
        with patch('file.StudentService', return_value=mock_student_instance):
            with patch('file.CoffeeSpentService', return_value=mock_coffee_instance):
                await process_file(file_path)
                
                # Проверяем вызовы
                mock_student_instance.insert_data.assert_called_once()
                mock_coffee_instance.insert_data.assert_called_once()


def test_import_file():
    """Проверка импорта file.py"""
    import file
    assert hasattr(file, 'process_file')
    assert callable(file.process_file)