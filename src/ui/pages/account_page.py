from selenium.webdriver.common.by import By

from src.ui.pages.base_page import BasePage


class AccountPage(BasePage):
    USER_MENU_BUTTON = (By.ID, "menu")
    SIGN_OUT_LINK = (By.CSS_SELECTOR, "[data-test='nav-sign-out']")

    def logout(self):
        self.click(self.USER_MENU_BUTTON)
        self.click(self.SIGN_OUT_LINK)

    def wait_for_redirect_to_login(self):
        self.wait_for_url("/auth/login")