import pytest
from main import BooksCollector

# --- ТЕСТЫ ДЛЯ add_new_book ---
class TestAddNewBook:
    def test_add_new_book_adds_valid_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        assert 'Гарри Поттер' in collector.get_books_genre()

    def test_add_new_book_does_not_add_duplicate(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Гарри Поттер')
        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize('name', ['', 'A' * 41])
    def test_add_new_book_does_not_add_invalid_length(self, collector, name):
        """Проверяем, что книги короче 1 символа или длиннее 40 не добавляются."""
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()


# --- ТЕСТЫ ДЛЯ set_book_genre и get_book_genre ---
class TestBookGenre:
    def test_set_book_genre_sets_valid_genre(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_set_book_genre_ignores_invalid_genre(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Неизвестный жанр')
        assert collector.get_book_genre('Гарри Поттер') == '' # Жанр не установился

    def test_set_book_genre_ignores_missing_book(self, collector):
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert 'Несуществующая книга' not in collector.get_books_genre()

    def test_get_book_genre_returns_none_for_missing_book(self, collector):
        assert collector.get_book_genre('Нет такой книги') is None


# --- ТЕСТЫ ДЛЯ get_books_with_specific_genre ---
class TestGetBooksWithSpecificGenre:
    def test_get_books_with_specific_genre_returns_correct_list(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.set_book_genre('Книга 1', 'Фантастика')
        collector.set_book_genre('Книга 2', 'Ужасы')
        assert collector.get_books_with_specific_genre('Фантастика') == ['Книга 1']


class TestGetBooksGenre:
    def test_get_books_genre_returns_empty_dict_initially(self, collector):
        # Проверяем, что при создании коллектора словарь пуст
        assert collector.get_books_genre() == {}

    def test_get_books_genre_returns_correct_dict(self, collector):
        # Добавляем книгу и устанавливаем жанр
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        
        # Ожидаемый результат — словарь с одной парой ключ-значение
        expected_dict = {'Гарри Поттер': 'Фантастика'}
        
        # Проверяем, что метод возвращает именно то, что мы ожидаем
        assert collector.get_books_genre() == expected_dict

    def test_get_books_genre_returns_dict_with_empty_genre(self, collector):
        # Проверяем, что если книгу добавили, но жанр не указали, 
        # в словаре она все равно есть, но со значением пустой строки
        collector.add_new_book('Книга без жанра')
        expected_dict = {'Книга без жанра': ''}
        assert collector.get_books_genre() == expected_dict

class TestGetListOfFavoritesBooks:
    def test_get_list_of_favorites_books_returns_empty_list_initially(self, collector):
        # Проверяем, что изначально список избранного пуст
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_correct_list(self, collector):
        # Добавляем две книги и обе кладем в избранное
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_book_in_favorites('Книга 1')
        collector.add_book_in_favorites('Книга 2')
        
        # Ожидаем список из этих двух книг
        expected_list = ['Книга 1', 'Книга 2']
        
        # Проверяем, что метод возвращает список (тип list) и он совпадает с ожидаемым
        assert collector.get_list_of_favorites_books() == expected_list

# --- ТЕСТЫ ДЛЯ get_books_for_children ---
class TestGetBooksForChildren:
    def test_get_books_for_children_filters_age_restricted(self, collector):
        collector.add_new_book('Детская книга')
        collector.add_new_book('Страшная книга')
        collector.set_book_genre('Детская книга', 'Мультфильмы')
        collector.set_book_genre('Страшная книга', 'Ужасы')

        children_books = collector.get_books_for_children()
        assert 'Детская книга' in children_books
        assert 'Страшная книга' not in children_books # Ужасы отфильтрованы

    def test_get_books_for_children_ignores_books_without_genre(self, collector):
        collector.add_new_book('Книга без жанра')
        assert 'Книга без жанра' not in collector.get_books_for_children()


# --- ТЕСТЫ ДЛЯ ИЗБРАННОГО (favorites) ---
class TestFavorites:
    def test_add_book_in_favorites_adds_existing_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert 'Гарри Поттер' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_ignores_missing_book(self, collector):
        collector.add_book_in_favorites('Несуществующая книга')
        assert collector.get_list_of_favorites_books() == []

    def test_add_book_in_favorites_does_not_add_duplicate(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_removes_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.delete_book_from_favorites('Гарри Поттер')
        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_ignores_missing_book(self, collector):
        # Проверяем, что удаление несуществующей книги из избранного не вызывает ошибок
        collector.delete_book_from_favorites('Несуществующая книга')
        assert collector.get_list_of_favorites_books() == []


# --- НОВЫЕ ТЕСТЫ (которые просил добавить ревьюер) ---
class TestGetMethods:
    def test_get_books_genre_returns_empty_dict_initially(self, collector):
        assert collector.get_books_genre() == {}

    def test_get_books_genre_returns_correct_dict(self, collector):
        collector.add_new_book('Книга 1')
        collector.set_book_genre('Книга 1', 'Фантастика')
        expected = {'Книга 1': 'Фантастика'}
        assert collector.get_books_genre() == expected

    def test_get_list_of_favorites_books_returns_empty_list_initially(self, collector):
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_correct_list(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_book_in_favorites('Книга 1')
        assert collector.get_list_of_favorites_books() == ['Книга 1']
