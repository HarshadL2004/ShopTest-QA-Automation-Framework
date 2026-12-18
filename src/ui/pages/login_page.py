from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.ui.pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "[data-test='login-submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='login-error']")

    def load(self):
        self.driver.get(f"{self.base_url}/auth/login")
        self.wait_for_cloudflare_challenge_to_clear()

    def login(self, email, password):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def wait_for_redirect_to_account(self):
        result = self.wait.until(
            EC.any_of(
                EC.url_contains("/account"),
                EC.visibility_of_element_located(self.ERROR_MESSAGE),
            )
        )
        if self.driver.current_url.find("/account") == -1:
            raise AssertionError(f"Login was rejected: {result.text}")
        self.wait_for_cloudflare_challenge_to_clear()

    def get_error_message_text(self):
        return self.get_text(self.ERROR_MESSAGE)