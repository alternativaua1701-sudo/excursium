from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ExcursionsListPage(BasePage):
    FILTER_CONTAINER = (By.CSS_SELECTOR, ".sidebar.sidebar-filter")
    FILTER_OPTION_CHECKBOXES = (By.CSS_SELECTOR, ".sidebar-filter label input[type='checkbox']")
    SHOW_MORE_BUTTON = (By.CSS_SELECTOR, ".btn.show-more")
    EXCURSION_CARD = (By.CSS_SELECTOR, ".card.card-excursion")
    ADD_TO_FAVORITE_BUTTON = (By.CSS_SELECTOR, ".favorite.btn.btn-outline-primary")

    def click_filter_checkbox(self, checkbox_index=0):
        checkboxes = self.find_elements(self.FILTER_OPTION_CHECKBOXES)
        checkboxes[checkbox_index].click()

    def click_show_more(self):
        self.find_element(self.SHOW_MORE_BUTTON).click()

    def add_first_excursion_to_favorite(self):
        cards = self.find_elements(self.EXCURSION_CARD)
        cards[0].find_element(*self.ADD_TO_FAVORITE_BUTTON).click()