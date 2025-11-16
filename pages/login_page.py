
from selenium.webdriver.common.by import By
from .locators import LoginPageLocators, HomePageLocators
from .base_page import BasePage
from utils.config import Config



class LoginPage(BasePage):
    """Page Object Model for Login Page"""

    def __init__(self, driver):
        super().__init__(driver)
        self.email_field = LoginPageLocators.EMAIL_FIELD
        self.password_field = LoginPageLocators.PASSWORD_FIELD
        self.login_btn = LoginPageLocators.LOGIN_BUTTON
        self.error_msg = LoginPageLocators.ERROR_MSG

    def load(self):
        self.driver.get(Config.BASE_URL)
        self.wait_for_page_load()

    def wait_for_page_load(self):
        self.wait.wait_for_element_visible(self.email_field)


    def enter_email(self, email):
        self.enter_text_in_field(self.email_field, email)

    def enter_password(self, password):
        self.enter_text_in_field(self.password_field, password)

    def enter_text_in_field(self, locator, text):
        print(f"[LoginPage] Entering text in field: {locator} -> {text}")
        super().enter_text_in_field(locator, text)




    def click_login(self):
        self.click_element(self.login_btn)

    def get_error_message(self, custom_selectors=None, timeout=5):
        default_selectors = [
            LoginPageLocators.ERROR_MSG_INCORRECT,
            LoginPageLocators.ERROR_MSG_ENTERED,
            LoginPageLocators.ERROR_MSG_CLASS,
            LoginPageLocators.ERROR_MSG_ID,
            LoginPageLocators.ERROR_MSG_ALERT,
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

    def logout(self):
        """Logout from the application if logged in"""
        try:
            # Wait for profile icon to be visible and clickable
            self.wait.wait_for_element_visible(HomePageLocators.PROFILE_ICON, timeout=5)
            profile_icon = self.wait.wait_for_element_clickable(HomePageLocators.PROFILE_ICON, timeout=5)
            profile_icon.click()
            # Wait for logout button to be clickable
            logout_btn = self.wait.wait_for_element_clickable(HomePageLocators.LOGOUT_BUTTON, timeout=5)
            logout_btn.click()
            return True
        except Exception:
            # If not logged in, or elements not found, just skip
            return False
