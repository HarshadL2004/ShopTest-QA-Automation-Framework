from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.ui.pages.base_page import BasePage


class HomePage(BasePage):
    PRODUCT_CARDS = (By.CSS_SELECTOR, "a[data-test^='product-']")

    def load(self):
        self.driver.get(self.base_url)
        self.wait_for_cloudflare_challenge_to_clear()

    def open_first_product(self):
        self.wait.until(EC.element_to_be_clickable(self.PRODUCT_CARDS)).click()