from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ExcursionDetailPage(BasePage):
    PARTICIPANTS_INPUT = (By.CSS_SELECTOR, "input[type='number'][name='participants']")
    CALCULATE_PRICE_BUTTON = (By.CSS_SELECTOR, ".btn.calc-price")
    TOTAL_PRICE_LABEL = (By.CSS_SELECTOR, ".final-price")

    def set_participants_and_calculate(self, participants):
        self.find_element(self.PARTICIPANTS_INPUT).clear()
        self.find_element(self.PARTICIPANTS_INPUT).send_keys(participants)
        self.find_element(self.CALCULATE_PRICE_BUTTON).click()

    def get_total_price(self):
        price_text = self.find_element(self.TOTAL_PRICE_LABEL).text.strip()
        return float(price_text.split(":")[1].strip().replace("₽", ""))