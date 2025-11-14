# DIPLOMA: Автоматизация тестирования UI и API для КиноПоиска

Финальный проект по автоматизации тестирования.

## 🎯 О проекте
Этот проект содержит набор автоматических тестов для веб-сайта [КиноПоиск](https://www.kinopoisk.ru/). 
Проект реализует комплексную проверку функциональности, включая UI-тесты (на Selenium) и API-тесты (через официальное API КиноПоиска).

## 🛠 Технологический стек

- Язык программирования: Python 3.8+
- Фреймворк для тестирования: Pytest
- UI-автоматизация: Selenium WebDriver
- API-тестирование: Requests
- Управление зависимостями: pip
- Управление окружением: python-dotenv
- Реporting: Allure Framework
- Управление драйверами: WebDriver Manager

## 📁 Структура проекта

### Корневая директория (DIPLOMA/)
- **config/** - Конфигурационные файлы проекта
  - `settings.py` - Основные настройки проекта (API URL, токены, базовые URL)
- **helpers/** - Основные классы для тестирования
  - `kinopoisk_api.py` - Класс KinopoiskAPI (все методы для API-тестов)
  - `kinopoisk_ui.py` - Класс KinopoiskUI (все методы для UI-тестов + Captcha обработка)
- **tests/** - Тестовые сценарии
  - `test_api.py` - API-тесты для работы с Kinopoisk.dev
  - `test_ui_kinopoisk.py` - UI-тесты для сайта kinopoisk.ru
- **testdata/** - Тестовые данные
  - `test_data.json` - Данные для тестов в формате JSON
- **allure-results/** - Результаты выполнения тестов для генерации отчетов Allure
- **.env** - Файл с переменными окружения
- **requirements.txt** - Список зависимостей Python
- **pytest.ini** - Конфигурация Pytest
- **conftest.py** - Фикстуры Pytest
- **README.md** - Документация проекта

## ⚙️ Настройка окружения
### Предварительные требования
- Установите Python 3.8 или новее
- Установите Git
- Установите Google Chrome

# 📋 Инструкция по запуску
### 1. Клонирование и настройка окружения
  - Клонируйте репозиторий  
     git clone <URL-вашего-репозитория>  
     cd DIPLOMA
### 2. Создайте виртуальное окружение  
  - python -m venv venv
### 3. Активируйте виртуальное окружение
  - Windows:  
      venv\Scripts\activate
  - macOS/Linux:  
    source venv/bin/activate
### 4. Установите зависимости  
    pip install -r requirements.txt  

### 5. Настройка API токена (ОБЯЗАТЕЛЬНЫЙ ШАГ!)
- Создайте файл .env в корне проекта 
    - Windows: type nul > .env 
    - macOS/Linux: touch .env
- Откройте файл .env в редакторе и добавьте:
    - echo KINOPOISK_API_TOKEN=ваш_токен_здесь > .env
  
#### Где взять токен:
 - Перейдите на [Kinopoisk.dev](https://poiskkino.dev/)
 - Зарегистрируйтесь и получите бесплатный API ключ
 - Скопируйте токен и вставьте в файл .env: text
KINOPOISK_API_TOKEN= "ваш токен"

### 6. Проверка установки
- Проверьте, что зависимости установлены 
    - pip list | grep -E "(pytest|selenium|requests)"

#### Должны увидеть:
- pytest      7.4.0
- selenium    4.15.0
- requests    2.31.0

## 🚀 Запуск тестов
### Запуск всех тестов
- pytest
### Запуск с подробным выводом
- pytest -v
### Запуск конкретного файла с тестами
- pytest tests/test_ui_kinopoisk.py -v  
- pytest tests/test_api.py -v

### Запуск с генерацией отчетов Allure
#### Запуск тестов с сохранением результатов для Allure
- pytest tests/ -v --alluredir=allure-results

#### Генерация HTML-отчета
- allure generate allure-results -o allure-report --clean

#### Просмотр отчета
- allure open allure-report

### ⚠️ Важные моменты
Если API тесты не проходят:
- Проверьте, что файл .env создан в корне проекта
- Убедитесь, что токен введен правильно без кавычек
- Проверьте, что виртуальное окружение активировано
- Обязательно проверьте, что у вас выключен vpn

Если UI тесты просят решить капчу:  
- Это нормальное поведение!
- У вас есть 2 минуты, чтобы решить капчу в браузере
- После решения тест продолжится автоматически
- Обязательно проверьте, что у вас выключен vpn

Если возникают ошибки с Chrome:
- Убедитесь, что Google Chrome установлен
- Можно обновить драйвер: webdriver-manager update

### Решение частых проблем
- Ошибка: "ModuleNotFoundError: No module named 'dotenv'"  
pip install python-dotenv
- Ошибка: "KINOPOISK_API_TOKEN is None"  
Проверьте наличие файла .env в корне проекта  

Убедитесь, что в файле есть строка: KINOPOISK_API_TOKEN=ваш_токен

- Ошибка: "Chrome not found"  
Установите Google Chrome  
Или укажите путь к Chrome в коде

## 📋 Описание тестов
### 🖥 UI-тесты (test_ui_kinopoisk.py)
- test_open_main_page - Проверка загрузки главной страницы КиноПоиска
- test_search_movie - Тестирование функциональности поиска фильмов
- test_main_elements - Проверка видимости основных элементов интерфейса
- test_movie_page - Тестирование загрузки страницы конкретного фильма
- test_navigation - Проверка базовой навигации по сайту

Особенность: UI-тесты включают интеллектуальную систему обработки CAPTCHA с ожиданием ручного ввода в течение 2 минут.

### 🔌 API-тесты (test_api.py)
- test_get_movie_by_id - Получение детальной информации о фильме по ID
- test_search_movies_by_name - Поиск фильмов по названию
- test_search_movies_by_filters - Поиск с применением фильтров (год, жанр)
- test_search_series - Поиск сериалов по типу контента
- test_authorization - Проверка обработки ошибок авторизации (401 Unauthorized)

## 🏗 Архитектура проекта
#### KinopoiskAPI класс
  - Централизованная работа с API Kinopoisk.dev
  - Все методы для тестирования API
  - Работа с тестовыми данными

#### KinopoiskUI класс
  - Унифицированный класс для UI тестирования
  - Включает обработку CAPTCHA
  - Содержит все Page Object методы
  - Управление браузером и ожиданиями

## ⚙️ Конфигурация Pytest
Файл pytest.ini содержит базовые настройки:
[pytest]
- testpaths = tests
- python_files = *test*.py
- python_classes = *Test*
- python_functions = *test*
- addopts = --alluredir=allure-results

## 📦 Зависимости проекта
Основные зависимости перечислены в requirements.txt:

- pytest==7.4.0
- selenium==4.15.0
- requests==2.31.0
- allure-pytest==2.13.2
- python-dotenv==1.0.0
- webdriver-manager==4.0.1
- pytest-html==4.1.0

## 🔗 Полезные ссылки
- [Документация Pytest](https://docs.pytest.org/en/stable/)
- [Документация Selenium](https://www.selenium.dev/documentation/)
- [Документация Allure Framework](https://allurereport.org/docs/)
- [API КиноПоиска ](https://kinopoisk.dev/)
- [Синтаксис Markdown](https://www.markdownguide.org/basic-syntax/)
