import pytest
from main import BooksCollector

# --- ФИКСТУРЫ ---
@pytest.fixture
def collector():
    """Фикстура, которая создает новый экземпляр коллектора перед каждым тестом."""
    return BooksCollector()


# --- ТЕСТЫ ДЛЯ add_new_book ---
def test_add_new_book_adds_valid_book(collector):
    collector.add_new_book('Гарри Поттер')
    assert 'Гарри Поттер' in collector.get_books_genre()

def test_add_new_book_does_not_add_duplicate(collector):
    collector.add_new_book('Гарри Поттер')
    collector.add_new_book('Гарри Поттер')
    assert len(collector.get_books_genre()) == 1

@pytest.mark.parametrize('name', ['', 'А' * 41])
def test_add_new_book_does_not_add_invalid_length(collector, name):
    """Проверяем, что книги короче 1 символа или длиннее 40 не добавляются."""
    collector.add_new_book(name)
    assert name not in collector.get_books_genre()


# --- ТЕСТЫ ДЛЯ set_book_genre и get_book_genre ---
def test_set_book_genre_sets_valid_genre(collector):
    collector.add_new_book('Гарри Поттер')
    collector.set_book_genre('Гарри Поттер', 'Фантастика')
    assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

def test_set_book_genre_ignores_invalid_genre(collector):
    collector.add_new_book('Гарри Поттер')
    collector.set_book_genre('Гарри Поттер', 'Неизвестный жанр')
    assert collector.get_book_genre('Гарри Поттер') == '' # Жанр не установился

def test_set_book_genre_ignores_missing_book(collector):
    collector.set_book_genre('Несуществующая книга', 'Фантастика')
    assert 'Несуществующая книга' not in collector.get_books_genre()

def test_get_book_genre_returns_none_for_missing_book(collector):
    assert collector.get_book_genre('Нет такой книги') is None


# --- ТЕСТЫ ДЛЯ get_books_with_specific_genre ---
def test_get_books_with_specific_genre_returns_correct_list(collector):
    collector.add_new_book('Книга 1')
    collector.add_new_book('Книга 2')
    collector.set_book_genre('Книга 1', 'Фантастика')
    collector.set_book_genre('Книга 2', 'Ужасы')
    assert collector.get_books_with_specific_genre('Фантастика') == ['Книга 1']


# --- ТЕСТЫ ДЛЯ get_books_for_children ---
def test_get_books_for_children_filters_age_restricted(collector):
    collector.add_new_book('Детская книга')
    collector.add_new_book('Страшная книга')
    collector.set_book_genre('Детская книга', 'Мультфильмы')
    collector.set_book_genre('Страшная книга', 'Ужасы')
    
    children_books = collector.get_books_for_children()
    assert 'Детская книга' in children_books
    assert 'Страшная книга' not in children_books # Ужасы отфильтрованы

def test_get_books_for_children_ignores_books_without_genre(collector):
    collector.add_new_book('Книга без жанра')
    assert 'Книга без жанра' not in collector.get_books_for_children()


# --- ТЕСТЫ ДЛЯ FAVORITES ---
def test_add_book_in_favorites_adds_existing_book(collector):
    collector.add_new_book('Гарри Поттер')
    collector.add_book_in_favorites('Гарри Поттер')
    assert 'Гарри Поттер' in collector.get_list_of_favorites_books()

def test_add_book_in_favorites_ignores_missing_book(collector):
    collector.add_book_in_favorites('Несуществующая книга')
    assert collector.get_list_of_favorites_books() == []

def test_add_book_in_favorites_does_not_add_duplicate(collector):
    collector.add_new_book('Гарри Поттер')
    collector.add_book_in_favorites('Гарри Поттер')
    collector.add_book_in_favorites('Гарри Поттер')
    assert len(collector.get_list_of_favorites_books()) == 1

def test_delete_book_from_favorites_removes_book(collector):
    collector.add_new_book('Гарри Поттер')
    collector.add_book_in_favorites('Гарри Поттер')
    collector.delete_book_from_favorites('Гарри Поттер')
    assert collector.get_list_of_favorites_books() == []

def test_delete_book_from_favorites_ignores_missing_book(collector):
    # Проверяем, что удаление несуществующей книги из избранного не вызывает ошибок
    collector.delete_book_from_favorites('Несуществующая книга')
    assert collector.get_list_of_favorites_books() == []