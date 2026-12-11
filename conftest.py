import sys
import os

# Добавляем корневую папку проекта в путь поиска модулей
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# conftest.py
import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    """Фикстура, которая создает новый экземпляр коллектора перед каждым тестом."""
    return BooksCollector()
