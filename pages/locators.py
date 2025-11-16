"""
locators.py
All element locators used in the framework, organized by page.
"""

from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_FIELD = (By.ID, "email")
    PASSWORD_FIELD = (By.ID, "pass")
    LOGIN_BUTTON = (By.NAME, "login")
    ERROR_MSG = (
        By.XPATH,
        "//div[contains(@class,'error') or contains(@id,'error') or contains(text(),'incorrect') or contains(text(),'entered')]"
    )
    ERROR_MSG_INCORRECT = (By.XPATH, "//div[contains(text(),'incorrect')]")
    ERROR_MSG_ENTERED = (By.XPATH, "//div[contains(text(),'entered')]")
    ERROR_MSG_CLASS = (By.XPATH, "//div[contains(@class,'error')]")
    ERROR_MSG_ID = (By.XPATH, "//div[contains(@id,'error')]")
    ERROR_MSG_ALERT = (By.XPATH, "//div[@role='alert']")

class HomePageLocators:
    SEARCH_BAR = (By.XPATH, "//input[@aria-label='Search Facebook']")
    PROFILE_ICON = (By.XPATH, "//div[@aria-label='Your profile']")
    NAV_HOME = (By.XPATH, "//a[@href='/home']")
    NAV_SETTINGS = (By.XPATH, "//a[@href='/settings']")
    LOGOUT_BUTTON = (By.XPATH, "//*[contains(text(), 'Log out')]")
    # Add more as per your homepage elements
