import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
import sys
from pathlib import Path

# Добавляем src в путь
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


@pytest.fixture(scope="session")
def event_loop():
    """Создаёт event loop для тестов"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_db_session():
    """Создаёт мок для сессии БД"""
    session = AsyncMock()
    session.execute = AsyncMock()
    session.commit = AsyncMock()
    session.rollback = AsyncMock()
    session.begin = AsyncMock()
    return session


@pytest.fixture
def mock_student_service():
    """Создаёт полностью замоканный StudentService"""
    from db.service.student import StudentService
    
    # Создаём мок для сервиса
    service = MagicMock(spec=StudentService)
    service.insert_data = AsyncMock()
    service.get_pk = AsyncMock()
    service.session = AsyncMock()
    
    return service


@pytest.fixture
def mock_coffee_service():
    """Создаёт полностью замоканный CoffeeSpentService"""
    from db.service.coffee_spent import CoffeeSpentService
    
    # Создаём мок для сервиса
    service = MagicMock(spec=CoffeeSpentService)
    service.insert_data = AsyncMock()
    service.calculate_mediana = AsyncMock()
    service.truncate_tables = AsyncMock()
    service.session = AsyncMock()
    
    return service


@pytest.fixture
def sample_csv_data():
    """Фикстура с тестовыми данными CSV"""
    return [
        {'student': 'Иванов Иван', 'coffee_spent': '250.50', 'date': '2024-06-01'},
        {'student': 'Иванов Иван', 'coffee_spent': '300.00', 'date': '2024-06-02'},
        {'student': 'Петров Петр', 'coffee_spent': '180.00', 'date': '2024-06-01'},
        {'student': 'Петров Петр', 'coffee_spent': '200.00', 'date': '2024-06-02'},
        {'student': 'Сидорова Анна', 'coffee_spent': '450.00', 'date': '2024-06-01'},
    ]