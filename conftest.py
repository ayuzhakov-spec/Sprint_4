import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()
