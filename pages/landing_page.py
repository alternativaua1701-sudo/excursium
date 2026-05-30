from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LandingPage(BasePage):
    SEARCH_FIELD = (By.CSS_SELECTOR, "input.form-control[placeholder='Куда едем?']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button.btn.btn-primary")
    REGISTER_LINK = (By.LINK_TEXT, "Регистрация")
    LOGIN_LINK = (By.LINK_TEXT, "Войти")

    def search_excurions(self, query):
        self.find_element(self.SEARCH_FIELD).send_keys(query)
        self.find_element(self.SEARCH_BUTTON).click()

    def go_to_registration(self):
        self.find_element(self.REGISTER_LINK).click()

    def go_to_login(self):
        self.find_element(self.LOGIN_LINK).click()