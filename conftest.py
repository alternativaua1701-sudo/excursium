import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import os


# 1. Эта функция добавляет наши собственные параметры (--webdriver, --webdriver-path) в pytest
def pytest_addoption(parser):
    parser.addoption(
        "--webdriver",  # <-- Переименовали на --webdriver
        action="store",
        default="chrome",
        help="Тип браузера: chrome (по умолчанию) или firefox"
    )
    parser.addoption(
        "--webdriver-path",  # <-- Переименовали на --webdriver-path
        action="store",
        default=None,
        help="Полный путь к исполняемому файлу драйвера (chromedriver/geckodriver)"
    )


# 2. Эта фикстура считывает параметры, переданные из командной строки
@pytest.fixture(scope="function")
def driver(request):
    # Получаем значения из командной строки
    browser_name = request.config.getoption("--webdriver")  # <-- Читаем --webdriver
    driver_path = request.config.getoption("--webdriver-path")  # <-- Читаем --webdriver-path

    # Настраиваем драйвер в зависимости от выбранного браузера
    if browser_name.lower() == "chrome":
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        # Если путь к драйверу указан через параметр, используем его.
        # Если нет - pytest попытается найти chromedriver в PATH.
        driver = webdriver.Chrome(
            options=chrome_options,
            service=webdriver.ChromeService(executable_path=driver_path) if driver_path else None
        )
    elif browser_name.lower() == "firefox":
        # Аналогично для Firefox, если понадобится в будущем
        firefox_options = FirefoxOptions()
        driver = webdriver.Firefox(
            options=firefox_options,
            service=webdriver.FirefoxService(executable_path=driver_path) if driver_path else None
        )
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")

    driver.implicitly_wait(10)

    # Передаем управление тесту
    yield driver

    # Действия после завершения теста (очистка)
    driver.quit()