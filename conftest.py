import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()
