from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

from src.ui.pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = (By.ID, "btn-add-to-cart")
    CART_QUANTITY_BADGE = (By.CSS_SELECTOR, "[data-test='cart-quantity']")
    CART_NAV_LINK = (By.CSS_SELECTOR, "[data-test='nav-cart']")

    def __init__(self, driver, ui_base_url):
        super().__init__(driver, ui_base_url)
        self.wait = WebDriverWait(driver, 30)

    def add_to_cart(self):
        self.wait.until(EC.visibility_of_element_located(self.ADD_TO_CART_BUTTON))
        self.click(self.ADD_TO_CART_BUTTON)

    def get_cart_quantity(self):
        return self.get_text(self.CART_QUANTITY_BADGE)

    def go_to_cart(self):
        self.click(self.CART_NAV_LINK)