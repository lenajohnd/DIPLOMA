import allure
from helpers.kinopoisk_ui import KinopoiskUI


@allure.epic("UI Tests")
class TestKinopoiskUI:

    @allure.title("1. Открытие главной страницы")
    def test_open_main_page(self, ui_client: KinopoiskUI):
        """Проверка открытия главной страницы."""
        ui_client.open_main_page()
        assert ui_client.check_main_page_title()

    @allure.title("2. Поиск фильма")
    def test_search_movie(self, ui_client: KinopoiskUI):
        """Проверка поиска фильма."""
        ui_client.open_main_page()
        search_success = ui_client.search_movie()
        assert search_success, "Поиск не выполнился после нескольких попыток"

    @allure.title("3. Основные элементы страницы")
    def test_main_elements(self, ui_client: KinopoiskUI):
        """Проверка основных элементов."""
        ui_client.open_main_page()
        assert ui_client.check_main_elements()

    @allure.title("4. Страница фильма")
    def test_movie_page(self, ui_client: KinopoiskUI):
        """Проверка страницы фильма."""
        page_loaded = ui_client.open_movie_page()
        assert page_loaded, "Страница все еще показывает капчу"

    @allure.title("5. Навигация по сайту")
    def test_navigation(self, ui_client: KinopoiskUI):
        """Проверка навигации."""
        navigation_ok = ui_client.check_navigation()
        assert navigation_ok
