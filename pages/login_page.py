from selenium.webdriver.common.by import By
from utils.waits import WaitHelper
from utils.config import Config


class LoginPage:
    """Page Object Model for Login Page"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitHelper(driver, timeout=Config.EXPLICIT_WAIT)

        # Locators
        self.email_field = (By.ID, "email")
        self.password_field = (By.ID, "pass")
        self.login_btn = (By.NAME, "login")

        # Covers all types of error messages
        self.error_msg = (
            By.XPATH,
            "//div[contains(@class,'error') or contains(@id,'error') "
            "or contains(text(),'incorrect') or contains(text(),'entered')]"
        )

    def load(self):
        self.driver.get(Config.BASE_URL)
        self.wait_for_page_load()

    def wait_for_page_load(self):
        self.wait.wait_for_element_visible(self.email_field)

    def enter_email(self, email):
        element = self.wait.wait_for_element_visible(self.email_field)
        element.clear()
        element.send_keys(email)

    def enter_password(self, password):
        element = self.wait.wait_for_element_visible(self.password_field)
        element.clear()
        element.send_keys(password)

    def enter_text_in_field(self, locator, text):
        element = self.wait.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    def click_element(self, locator):
        element = self.wait.wait_for_element_clickable(locator)
        element.click()

    def get_element_text(self, locator, timeout=None):
        try:
            element = self.wait.wait_for_element_visible(locator, timeout)
            return element.text.strip()
        except Exception:
            return ""

    def click_login(self):
        element = self.wait.wait_for_element_clickable(self.login_btn)
        element.click()

    def get_error_message(self, custom_selectors=None, timeout=5):
        default_selectors = [
            (By.XPATH, "//div[contains(text(),'incorrect')]"),
            (By.XPATH, "//div[contains(text(),'entered')]"),
            (By.XPATH, "//div[contains(@class,'error')]"),
            (By.XPATH, "//div[contains(@id,'error')]"),
            (By.XPATH, "//div[@role='alert']"),
        ]

        selectors = custom_selectors if custom_selectors else default_selectors
        element = self.wait.wait_for_any_element_visible(selectors, timeout)

        return element.text.strip() if element else ""

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def is_login_button_visible(self):
        try:
            self.wait.wait_for_element_visible(self.login_btn, timeout=5)
            return True
        except Exception:
            return False
