import sys
import os

# Эта строка добавляет папку проекта в пути поиска Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    """Фикстура, которая создает новый экземпляр коллектора перед каждым тестом."""
    return BooksCollector()
