from pages.base_page import BasePage
from selenium.webdriver.common.by import By  # Важно: импортируем By

class AuthPage(BasePage):
    # Локаторы
    EMAIL_INPUT = (By.CSS_SELECTOR, "#email")  # Поле Email
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#password")  # Поле Password
    LOGIN_SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")  # Кнопка Войти
    REGISTER_LINK = (By.LINK_TEXT, "Регистрация")  # Ссылка Регистрация
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Забыли пароль?")  # Ссылка Забыт пароль?

    # Новый локатор для сообщений об ошибках
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-danger")  # Пример селектора

    def login_user(self, email, password):
        """Авторизация пользователя."""
        self.find_element(self.EMAIL_INPUT).send_keys(email)
        self.find_element(self.PASSWORD_INPUT).send_keys(password)
        self.find_element(self.LOGIN_SUBMIT).click()

    def get_error_message(self):
        """Получает текст сообщения об ошибке (если оно появилось)."""
        try:
            return self.find_element(self.ERROR_MESSAGE).text
        except:
            return ""

    def fill_firstname(self, value):
        """Заполняет поле 'Имя'."""
        # Если нужно заполнить имя, используйте соответствующий локатор
        pass

    def is_password_hidden(self):
        """
        Проверяет, скрыто ли поле пароля (тип input должен быть 'password').
        Возвращает True, если поле скрыто.
        """
        password_input = self.find_element(self.PASSWORD_INPUT)
        return password_input.get_attribute("type") == "password"