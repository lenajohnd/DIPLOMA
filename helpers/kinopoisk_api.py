import requests
import allure
from config.settings import Config, TEST_DATA


class KinopoiskAPI:
    """Унифицированный класс для работы с API КиноПоиска."""

    def __init__(self):
        self.base_url = Config.KINOPOISK_API_URL
        self.headers = {"X-API-KEY": Config.KINOPOISK_API_TOKEN}

    @allure.step("Получить информацию о фильме по ID")
    def get_movie_by_id(self, movie_id):
        """Получение детальной информации о фильме по его ID."""
        response = requests.get(
            f"{self.base_url}/movie/{movie_id}",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()

    @allure.step("Поиск фильмов по названию")
    def search_movies_by_name(self, name, limit=5):
        """Поиск фильмов по названию."""
        response = requests.get(
            f"{self.base_url}/movie",
            headers=self.headers,
            params={"name": name, "limit": limit}
        )
        response.raise_for_status()
        return response.json()

    @allure.step("Поиск фильмов с фильтрами")
    def search_movies_by_filters(self, year, genre, limit=5):
        """Поиск фильмов с фильтрами по году и жанру."""
        response = requests.get(
            f"{self.base_url}/movie",
            headers=self.headers,
            params={"year": year, "genres.name": genre, "limit": limit}
        )
        response.raise_for_status()
        return response.json()

    @allure.step("Поиск сериалов")
    def search_series(self, series_type, limit=5):
        """Поиск сериалов по типу."""
        response = requests.get(
            f"{self.base_url}/movie",
            headers=self.headers,
            params={"type": series_type, "limit": limit}
        )
        response.raise_for_status()
        return response.json()

    @allure.step("Проверка авторизации без токена")
    def check_authorization(self):
        """Проверка обработки ошибок авторизации."""
        response = requests.get(
            f"{self.base_url}/movie",
            headers={}  # Без токена
        )
        return response.status_code

    def get_test_movie_data(self, movie_key):
        """Получение тестовых данных о фильме."""
        return TEST_DATA["api"]["movies"][movie_key]

    def get_search_query(self, query_key):
        """Получение поискового запроса."""
        return TEST_DATA["api"]["search_queries"][query_key]

    def get_limit(self, limit_key="small"):
        """Получение лимита."""
        return TEST_DATA["api"]["limits"][limit_key]
