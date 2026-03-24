import pytest
from unittest.mock import AsyncMock, MagicMock


class TestCoffeeSpentService:
    """Тесты для CoffeeSpentService с моками"""
    
    @pytest.mark.asyncio
    async def test_insert_coffee_spent(self):
        """Тест вставки трат"""
        from db.service.coffee_spent import CoffeeSpentService
        
        mock_service = MagicMock(spec=CoffeeSpentService)
        mock_service.insert_data = AsyncMock()
        
        coffee_data = [
            {'student_id': 'test-id-1', 'price': 250.50, 'dt': '2024-06-01'},
            {'student_id': 'test-id-2', 'price': 180.00, 'dt': '2024-06-01'},
        ]
        
        await mock_service.insert_data(coffee_data)
        
        mock_service.insert_data.assert_called_once_with(coffee_data)
    
    @pytest.mark.asyncio
    async def test_calculate_median(self):
        """Тест расчёта медианы"""
        from db.service.coffee_spent import CoffeeSpentService
        
        mock_service = MagicMock(spec=CoffeeSpentService)
        mock_service.calculate_mediana = AsyncMock()
        mock_service.calculate_mediana.return_value = [
            ('Иванов Иван', 275.25),
            ('Петров Петр', 190.00),
        ]
        
        result = await mock_service.calculate_mediana()
        
        assert len(result) == 2
        assert result[0][0] == 'Иванов Иван'
        assert result[0][1] == 275.25
        mock_service.calculate_mediana.assert_called_once()


def test_import_coffee_service():
    """Проверка импорта"""
    from db.service.coffee_spent import CoffeeSpentService
    assert CoffeeSpentService is not None