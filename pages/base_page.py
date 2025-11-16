from utils.waits import WaitHelper
from utils.config import Config

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitHelper(driver, timeout=Config.EXPLICIT_WAIT)

    def click_element(self, locator):
        element = self.wait.wait_for_element_clickable(locator)
        element.click()

    def get_element_text(self, locator, timeout=None):
        try:
            element = self.wait.wait_for_element_visible(locator, timeout)
            return element.text.strip()
        except Exception:
            return ""

    def enter_text_in_field(self, locator, text):
        element = self.wait.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
