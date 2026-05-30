import pytest
import string
import random


# Вспомогательная функция для генерации длинных строк
def generate_long_string(length):
    letters = string.ascii_letters
    return "".join(random.choice(letters) for _ in range(length))


# Тесты авторизации
def test_login_with_valid_credentials(driver):
    """Позитивный тест: авторизация с валидными данными."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_login()

    auth_page = AuthPage(driver)
    auth_page.login_user("valid.user@example.com", "ValidPassword123")

    # Проверяем, что произошло успешное перенаправление (например, в профиль)
    assert "/profile" in driver.current_url or "Добро пожаловать" in driver.page_source


def test_login_with_invalid_email(driver):
    """Негативный тест: попытка войти с неправильным email."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_login()

    auth_page = AuthPage(driver)
    auth_page.login_user("wrong.email@example.com", "AnyPassword")

    # Проверяем появление сообщения об ошибке
    error_message = auth_page.get_error_message()
    assert "Неверный email" in error_message or "Invalid credentials" in error_message


def test_login_with_invalid_password(driver):
    """Негативный тест: попытка войти с неправильным паролем."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_login()

    auth_page = AuthPage(driver)
    auth_page.login_user("valid.user@example.com", "WrongPassword")

    # Проверяем появление сообщения об ошибке
    error_message = auth_page.get_error_message()
    assert "Неверный пароль" in error_message or "Invalid credentials" in error_message


# Тесты поля "Имя"
def test_firstname_length_limit(driver):
    """Проверка ограничения длины поля 'Имя' (256 символов)."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_registration()

    auth_page = AuthPage(driver)

    # Генерируем строку длиной 256 символов
    long_name = generate_long_string(256)
    auth_page.fill_firstname(long_name)

    # Проверяем, что форма принимает такое значение
    current_value = auth_page.find_element(auth_page.FIRSTNAME_INPUT).get_attribute("value")
    assert len(current_value) == 256, "Поле Имя должно принять 256 символов."


def test_firstname_length_overflow(driver):
    """Проверка ограничения длины поля 'Имя' (более 256 символов)."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_registration()

    auth_page = AuthPage(driver)

    # Генерируем строку длиной 257 символов
    too_long_name = generate_long_string(257)
    auth_page.fill_firstname(too_long_name)

    # Проверяем, что поле обрезало лишнюю букву
    current_value = auth_page.find_element(auth_page.FIRSTNAME_INPUT).get_attribute("value")
    assert len(current_value) == 256, "Поле Имя должно ограничить длину до 256 символов."


# Тест анонимизации пароля
def test_password_is_hidden(driver):
    """Проверка, что поле Пароль скрыто (тип input='password')."""
    from pages.landing_page import LandingPage
    from pages.auth_page import AuthPage

    driver.get("https://excursium.com")
    landing_page = LandingPage(driver)
    landing_page.go_to_login()

    auth_page = AuthPage(driver)

    # Проверяем, что поле пароля действительно скрыто
    assert auth_page.is_password_hidden(), "Поле Пароль должно быть скрытым!"