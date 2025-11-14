import os
import json
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Конфигурация проекта."""

    # API настройки
    KINOPOISK_API_URL = "https://api.kinopoisk.dev/v1.4"
    KINOPOISK_API_TOKEN = os.getenv("KINOPOISK_API_TOKEN")

    # UI настройки
    BASE_URL = "https://www.kinopoisk.ru"

    @staticmethod
    def load_test_data():
        """Загрузка тестовых данных из JSON файла."""
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(current_dir)
            test_data_path = os.path.join(project_root,
                                          'testdata', 'test_data.json')

            with open(test_data_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            raise Exception(f"Файл test_data.json не найден по пути: "
                            f"{test_data_path}")
        except json.JSONDecodeError:
            raise Exception("Ошибка чтения JSON файла")


# экземпляр тестовых данных
TEST_DATA = Config.load_test_data()
