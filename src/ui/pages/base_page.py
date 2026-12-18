from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, ui_base_url):
        self.driver = driver
        self.base_url = ui_base_url
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text, clear=False):
        element = self.find(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def wait_for_url(self, url_fragment):
        self.wait.until(EC.url_contains(url_fragment))

    def wait_for_cloudflare_challenge_to_clear(self):
        WebDriverWait(self.driver, 20).until_not(
            lambda d: "Just a moment" in d.title
        )