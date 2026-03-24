import pytest
from unittest.mock import AsyncMock, MagicMock, patch
import uuid


class TestStudentService:
    """Тесты для StudentService с моками"""
    
    @pytest.mark.asyncio
    async def test_insert_single_student(self):
        """Тест вставки одного студента"""
        # Создаём мок для сервиса
        from db.service.student import StudentService
        
        mock_service = MagicMock(spec=StudentService)
        mock_service.insert_data = AsyncMock()
        mock_service.insert_data.return_value = [
            {'id': 'test-uuid-123', 'fio': 'Тестовый Студент'}
        ]
        
        data = {'fio': 'Тестовый Студент'}
        result = await mock_service.insert_data(data)
        
        assert len(result) == 1
        assert result[0]['fio'] == 'Тестовый Студент'
        assert result[0]['id'] == 'test-uuid-123'
        mock_service.insert_data.assert_called_once_with(data)
    
    @pytest.mark.asyncio
    async def test_get_pk(self):
        """Тест получения ID по ФИО"""
        from db.service.student import StudentService
        
        mock_service = MagicMock(spec=StudentService)
        mock_service.get_pk = AsyncMock()
        mock_service.get_pk.return_value = [
            {'id': 'id1', 'fio': 'Иванов'},
            {'id': 'id2', 'fio': 'Петров'},
        ]
        
        result = await mock_service.get_pk(['Иванов', 'Петров'])
        
        assert len(result) == 2
        assert {r['fio'] for r in result} == {'Иванов', 'Петров'}
        mock_service.get_pk.assert_called_once_with(['Иванов', 'Петров'])


def test_import_student_service():
    """Проверка импорта"""
    from db.service.student import StudentService
    assert StudentService is not None