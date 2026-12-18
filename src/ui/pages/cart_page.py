from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from src.ui.pages.base_page import BasePage


class CartPage(BasePage):
    QUANTITY_INPUT = (By.CSS_SELECTOR, "[data-test='product-quantity']")
    CART_TOTAL = (By.CSS_SELECTOR, "[data-test='cart-total']")

    def __init__(self, driver, ui_base_url):
        super().__init__(driver, ui_base_url)
        self.wait = WebDriverWait(driver, 25)

    def set_quantity(self, quantity):
        quantity_input = self.find(self.QUANTITY_INPUT)
        quantity_input.clear()
        quantity_input.send_keys(str(quantity))
        quantity_input.send_keys(Keys.TAB)

    def get_quantity(self):
        return self.find(self.QUANTITY_INPUT).get_attribute("value")

    def get_total(self):
        return self.get_text(self.CART_TOTAL)