import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import TEST_DATA
from selenium.common.exceptions import TimeoutException


class KinopoiskUI:
    """Унифицированный класс для UI тестов КиноПоиска
    (включая Captcha и Page методы)."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.captcha_timeout = 120

    def _check_captcha(self):
        """Проверка наличия капчи."""
        try:
            page_text = self.driver.page_source.lower()
            captcha_indicators = ["captcha", "капча", "робот",
                                  "smartcaptcha", "вы не робот"]
            return any(word in page_text for word in captcha_indicators)
        except Exception:
            return False

    def _wait_for_captcha_solution(self):
        """Ожидание решения капчи с увеличенным временем."""
        print("\n" + "=" * 50)
        print("ОБНАРУЖЕНА КАПЧА!")
        print("Пожалуйста, решите капчу в открывшемся браузере")
        print(f"У вас есть {self.captcha_timeout} секунд")
        print("После решения капчи тест продолжится автоматически")
        print("=" * 50)

        try:
            captcha_wait = WebDriverWait(self.driver,
                                         self.captcha_timeout,
                                         poll_frequency=10)
            captcha_solved = captcha_wait.until(
                lambda driver: not self._check_captcha()
            )

            if captcha_solved:
                print("Капча успешно решена! Продолжаем тесты...")
                return True
            else:
                print("Капча не была решена за отведенное время")
                return False

        except Exception as e:
            print(f"✗ Ошибка при ожидании капчи: {e}")
            return False

    def _safe_open_page(self, url):
        """Безопасное открытие страницы с улучшенной обработкой капчи."""
        print(f"Открываем страницу: {url}")
        self.driver.get(url)

        try:
            self.wait.until(EC.presence_of_element_located(
                (By.TAG_NAME, "body")))
        except TimeoutException:
            print("Страница загружается медленно...")

        if self._check_captcha():
            print("Обнаружена капча, начинаем ожидание...")
            if self._wait_for_captcha_solution():
                print("Перезагружаем страницу после решения капчи...")
                self.driver.get(url)
                try:
                    self.wait.until(EC.presence_of_element_located(
                        (By.TAG_NAME, "body")))
                except TimeoutException:
                    pass
                return True
            else:
                print("Не удалось решить капчу, пропускаем тест")
                return False
        else:
            print("Капчи нет, страница загружена успешно")
            return True

    def _is_search_visible(self):
        """Проверка видимости поисковой строки."""
        try:
            search_selectors = [
                "input[name='kp_query']",
                "[data-tid='search-input']",
                ".header-fresh-search-input",
                "input[placeholder*='фильм']",
                "input[placeholder*='кино']"
            ]

            for selector in search_selectors:
                try:
                    element = (self.driver.find_element
                               (By.CSS_SELECTOR, selector))
                    if element.is_displayed():
                        return True
                except Exception:
                    continue
            return False
        except Exception:
            return False

    def _search_movie(self, movie_name):
        """Выполнение поиска фильма."""
        try:
            search_selectors = [
                "input[name='kp_query']",
                "[data-tid='search-input']",
                ".header-fresh-search-input",
                "input[placeholder*='фильм']"
            ]

            search_input = None
            for selector in search_selectors:
                try:
                    search_input = (self.driver.find_element
                                    (By.CSS_SELECTOR, selector))
                    break
                except Exception:
                    continue

            if not search_input:
                return False

            search_input.clear()
            search_input.send_keys(movie_name)

            button_selectors = [
                "button[type='submit']",
                ".header-fresh-search-button",
                "[data-tid='search-button']"
            ]

            search_button = None
            for selector in button_selectors:
                try:
                    search_button = (self.driver.find_element
                                     (By.CSS_SELECTOR, selector))
                    break
                except Exception:
                    continue

            if search_button:
                search_button.click()
            else:
                search_input.submit()

            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
            except TimeoutException:
                pass

            return True

        except Exception as e:
            print(f"Ошибка при поиске: {e}")
            return False

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        """Открытие главной страницы с обработкой CAPTCHA."""
        url = TEST_DATA["ui"]["base_url"]
        if not self._safe_open_page(url):
            pytest.skip("Не удалось решить капчу")
        return self.driver

    @allure.step("Проверить заголовок главной страницы")
    def check_main_page_title(self):
        """Проверка заголовка главной страницы."""
        expected_title = TEST_DATA["ui"]["expected_titles"]["main_page"]
        return expected_title in self.driver.title

    @allure.step("Выполнить поиск фильма")
    def search_movie(self):
        """Выполнение поиска фильма."""
        assert self._is_search_visible()

        search_query = TEST_DATA["ui"]["search_queries"]["matrix"]
        retry_attempts = TEST_DATA["test_config"]["retry_attempts"]

        # Пробуем поиск несколько раз
        for attempt in range(retry_attempts):
            search_success = self._search_movie(search_query)
            if search_success:
                return True
            print(f"Попытка {attempt + 1} не удалась, пробуем еще раз...")

        return False

    @allure.step("Проверить основные элементы страницы")
    def check_main_elements(self):
        """Проверка основных элементов на странице."""
        return self._is_search_visible()

    @allure.step("Открыть страницу фильма")
    def open_movie_page(self):
        """Открытие страницы конкретного фильма."""
        url = TEST_DATA["ui"]["movie_page_url"]
        if not self._safe_open_page(url):
            pytest.skip("Не удалось решить капчу")
        return not self._check_captcha()

    @allure.step("Проверить навигацию")
    def check_navigation(self):
        """Проверка базовой навигации."""
        url = TEST_DATA["ui"]["base_url"]
        if not self._safe_open_page(url):
            pytest.skip("Не удалось решить капчу")
        return self.driver.current_url.startswith(url)
