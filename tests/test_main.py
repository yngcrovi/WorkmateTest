import pytest
from unittest.mock import Mock, patch, AsyncMock
import sys
from pathlib import Path
import os

# Добавляем src в путь
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


class TestMain:
    """Тесты для main.py - мок-версия без реальной БД"""
    
    @pytest.mark.asyncio
    async def test_main_async_with_report(self):
        """Асинхронный тест запуска с параметром --report"""
        from main import main_async
        
        # Создаём моки для аргументов
        with patch('main.ArgumentParser') as mock_parser:
            mock_args = Mock()
            mock_args.file = ['test.csv']
            mock_args.report = 'median-coffee'
            mock_parser.return_value.parse_args.return_value = mock_args
            
            # Мокаем process_file, мокаем на уровне main, а не напрямую
            with patch('main.process_file', new_callable=AsyncMock) as mock_process_file:
                # Создаём мок для CoffeeSpentService
                with patch('main.CoffeeSpentService') as mock_coffee_service:
                    mock_service_instance = AsyncMock()
                    mock_service_instance.calculate_mediana.return_value = [
                        ('Иванов Иван', 275.25),
                        ('Петров Петр', 190.00),
                        ('Сидорова Анна', 450.00)
                    ]
                    mock_coffee_service.return_value = mock_service_instance
                    
                    # Мокаем tabulate
                    with patch('main.tabulate') as mock_tabulate:
                        # Запускаем
                        await main_async()
                        
                        # Проверяем вызовы
                        mock_process_file.assert_called_once_with('test.csv')
                        mock_service_instance.calculate_mediana.assert_called_once()
                        mock_tabulate.assert_called_once()
                        mock_service_instance.truncate_tables.assert_called_once()
                        
                        # Проверяем, что tabulate вызван с правильными данными
                        call_args = mock_tabulate.call_args
                        assert call_args is not None
                        
                        data = call_args[0][0] if call_args[0] else None
                        headers = call_args[1].get('headers') if call_args[1] else None
                        
                        assert data is not None
                        assert headers is not None
                        assert headers == ['student', 'median_coffee']
                        assert len(data) == 3
                        assert data[0][0] == 'Иванов Иван'
                        assert abs(data[0][1] - 275.25) < 0.01
        
    @pytest.mark.asyncio
    async def test_main_async_with_files(self):
        """Асинхронный тест запуска с параметром --file"""
        # Создаём моки для аргументов
        with patch('main.ArgumentParser') as mock_parser:
            mock_args = Mock()
            mock_args.file = ['file1.csv', 'file2.csv']
            mock_args.report = None
            mock_parser.return_value.parse_args.return_value = mock_args
            
            # Мокаем process_file
            with patch('main.process_file') as mock_process_file:
                # Импортируем асинхронную функцию main
                from main import main_async
                
                # Запускаем
                await main_async()
                
                # Проверяем, что process_file вызван для каждого файла
                assert mock_process_file.call_count == 2
                mock_process_file.assert_any_call('file1.csv')
                mock_process_file.assert_any_call('file2.csv')
    
    @pytest.mark.asyncio
    async def test_main_async_with_both_params(self):
        """Тест запуска с обоими параметрами"""
        with patch('main.ArgumentParser') as mock_parser:
            mock_args = Mock()
            mock_args.file = ['file1.csv']
            mock_args.report = 'median-coffee'
            mock_parser.return_value.parse_args.return_value = mock_args
            
            with patch('main.process_file') as mock_process_file:
                with patch('main.CoffeeSpentService') as mock_coffee_service:
                    mock_service_instance = AsyncMock()
                    mock_coffee_service.return_value = mock_service_instance
                    
                    with patch('main.tabulate'):
                        from main import main_async
                        await main_async()
                        
                        # Должны выполняться оба действия
                        mock_process_file.assert_called_once_with('file1.csv')
                        mock_service_instance.calculate_mediana.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_main_async_without_params(self):
        """Тест запуска без параметров"""
        with patch('main.ArgumentParser') as mock_parser:
            mock_args = Mock()
            mock_args.file = None
            mock_args.report = None
            mock_parser.return_value.parse_args.return_value = mock_args
            
            with patch('main.process_file') as mock_process_file:
                with patch('main.CoffeeSpentService') as mock_coffee_service:
                    from main import main_async
                    await main_async()
                    
                    # Ничего не должно вызываться
                    mock_process_file.assert_not_called()
                    mock_coffee_service.assert_not_called()
    
    @pytest.mark.asyncio
    async def test_main_async_report_title_conversion(self):
        """Тест преобразования названия отчёта"""
        from main import main_async
        
        with patch('main.ArgumentParser') as mock_parser:
            mock_args = Mock()
            mock_args.file = ['test.csv']
            mock_args.report = 'median-coffee-report'
            mock_parser.return_value.parse_args.return_value = mock_args
            
            with patch('main.process_file', new_callable=AsyncMock) as mock_process_file:
                with patch('main.CoffeeSpentService') as mock_coffee_service:
                    mock_service_instance = AsyncMock()
                    mock_service_instance.calculate_mediana.return_value = [
                        ('Иванов Иван', 275.25)
                    ]
                    mock_coffee_service.return_value = mock_service_instance
                    
                    with patch('main.tabulate') as mock_tabulate:
                        await main_async()
                        
                        # Проверяем, что заголовок преобразован правильно
                        call_args = mock_tabulate.call_args
                        assert call_args is not None
                        
                        headers = call_args[1].get('headers') if call_args[1] else None
                        assert headers == ['student', 'median_coffee_report']
                        
                        # Проверяем, что файл обработан
                        mock_process_file.assert_called_once_with('test.csv')


class TestMainSync:
    """Тесты для синхронной обёртки main()"""
    
    @patch('asyncio.run')
    def test_main_calls_asyncio_run(self, mock_run):
        """Проверяет, что main() вызывает asyncio.run с main_async"""
        import main
        
        # Запускаем
        main.main()
        
        # Проверяем, что asyncio.run вызван
        mock_run.assert_called_once()
        
        # Получаем аргумент вызова
        args, _ = mock_run.call_args
        # Проверяем, что переданная функция - это main_async
        assert args[0].__name__ == 'main_async'


class TestMainCli:
    
    @pytest.fixture
    def mock_env(self, tmp_path):
        """Создаёт временный .env файл для тестов"""
        env_file = tmp_path / ".env"
        env_file.write_text("""
            DB_HOST=localhost
            DB_NAME=test_db
            DB_POSTGRES_USER=postgres
            DB_POSTGRES_PASSWORD=postgres
            DB_PORT=5432
        """)
        return env_file
    
    def test_main_cli_with_help(self):
        """Тест CLI с параметром --help"""
        import subprocess
        
        result = subprocess.run(
            [sys.executable, "src/main.py", "--help"],
            capture_output=True,
            text=True,
            cwd=Path(__file__).parent.parent
        )
        
        assert result.returncode == 0
        assert "--file" in result.stdout
        assert "--report" in result.stdout


# Простой тест для проверки импорта
def test_import_main():
    """Проверка, что main импортируется без ошибок и имеет нужные атрибуты"""
    import main
    assert hasattr(main, 'main_async')
    assert hasattr(main, 'main')
    assert callable(main.main_async)
    assert callable(main.main)


# Тест для проверки, что main_async работает с моками
@pytest.mark.asyncio
async def test_main_async_mocked_all():
    """Полный мок-тест main_async"""
    from main import main_async
    
    with patch('main.ArgumentParser') as mock_parser:
        mock_args = Mock()
        mock_args.file = ['test.csv']
        mock_args.report = 'test-report'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        with patch('main.process_file', new_callable=AsyncMock) as mock_process_file:
            with patch('main.CoffeeSpentService') as mock_coffee:
                # Создаём мок сервиса
                mock_service = AsyncMock()
                mock_service.calculate_mediana = AsyncMock(return_value=[('Test', 100.0)])
                mock_service.truncate_tables = AsyncMock()
                mock_coffee.return_value = mock_service
                
                with patch('main.tabulate') as mock_tabulate:
                    await main_async()
                    
                    # Проверяем вызовы
                    mock_process_file.assert_called_once_with('test.csv')
                    mock_service.calculate_mediana.assert_awaited_once()
                    mock_tabulate.assert_called_once()
                    mock_service.truncate_tables.assert_awaited_once()


# Тест для проверки обработки пустого отчёта
@pytest.mark.asyncio
async def test_main_async_empty_report():
    """Тест обработки пустого отчёта"""
    from main import main_async
    
    with patch('main.ArgumentParser') as mock_parser:
        mock_args = Mock()
        mock_args.file = ['test.csv']
        mock_args.report = 'empty-report'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        with patch('main.process_file', new_callable=AsyncMock) as mock_process_file:
            with patch('main.CoffeeSpentService') as mock_coffee:
                mock_service = AsyncMock()
                mock_service.calculate_mediana.return_value = [] 
                mock_coffee.return_value = mock_service
                
                with patch('main.tabulate') as mock_tabulate:
                    await main_async()
                    
                    mock_process_file.assert_called_once_with('test.csv')
                    mock_service.calculate_mediana.assert_called_once()
                    mock_tabulate.assert_called_once()
                    mock_service.truncate_tables.assert_called_once()


# Тест для проверки нескольких файлов с отчётом
@pytest.mark.asyncio
async def test_main_async_multiple_files_with_report():
    """Тест с несколькими файлами и отчётом"""
    with patch('main.ArgumentParser') as mock_parser:
        mock_args = Mock()
        mock_args.file = ['file1.csv', 'file2.csv', 'file3.csv']
        mock_args.report = 'test-report'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        with patch('main.process_file') as mock_process:
            with patch('main.CoffeeSpentService') as mock_coffee:
                mock_service = AsyncMock()
                mock_coffee.return_value = mock_service
                
                with patch('main.tabulate'):
                    from main import main_async
                    await main_async()
                    
                    # Должны обработаться все файлы
                    assert mock_process.call_count == 3
                    # И отчёт должен быть сформирован
                    mock_service.calculate_mediana.assert_called_once()