# conftest.py
import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    """Фикстура, которая создает новый экземпляр коллектора перед каждым тестом."""
    return BooksCollector()
