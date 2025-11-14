import allure
from helpers.kinopoisk_api import KinopoiskAPI


@allure.epic("API Tests")
class TestKinopoiskAPI:

    @allure.title("1. Получение информации о фильме по ID")
    def test_get_movie_by_id(self, api_client: KinopoiskAPI):
        """Получение детальной информации о фильме по его ID."""
        movie_data = api_client.get_test_movie_data("green_mile")

        response_data = api_client.get_movie_by_id(movie_data["id"])

        assert response_data["id"] == movie_data["id"]
        assert response_data["name"] == movie_data["name"]
        assert response_data["year"] == movie_data["year"]

    @allure.title("2. Поиск фильмов по названию")
    def test_search_movies_by_name(self, api_client: KinopoiskAPI):
        """Поиск фильмов по названию."""
        search_query = api_client.get_search_query("movie_name")
        limit = api_client.get_limit("small")

        response_data = api_client.search_movies_by_name(search_query, limit)

        assert "docs" in response_data
        assert len(response_data["docs"]) > 0

    @allure.title("3. Поиск фильмов по году и жанру")
    def test_search_movies_by_filters(self, api_client: KinopoiskAPI):
        """Поиск фильмов с фильтрами."""
        year = api_client.get_search_query("year")
        genre = api_client.get_search_query("genre")
        limit = api_client.get_limit("small")

        response_data = api_client.search_movies_by_filters(year, genre, limit)

        assert "docs" in response_data
        if len(response_data["docs"]) > 0:
            movie = response_data["docs"][0]
            assert movie["year"] == year

    @allure.title("4. Поиск сериалов")
    def test_search_series(self, api_client: KinopoiskAPI):
        """Поиск сериалов."""
        series_type = api_client.get_search_query("type")
        limit = api_client.get_limit("small")

        response_data = api_client.search_series(series_type, limit)

        assert "docs" in response_data
        if len(response_data["docs"]) > 0:
            assert response_data["docs"][0]["type"] == series_type

    @allure.title("5. Проверка авторизации")
    def test_authorization(self, api_client: KinopoiskAPI):
        """Проверка обработки ошибок авторизации."""
        status_code = api_client.check_authorization()
        assert status_code == 401
