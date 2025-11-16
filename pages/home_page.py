
from .locators import HomePageLocators
from .base_page import BasePage
from utils.config import Config

class HomePage(BasePage):
    """Page Object Model for Facebook Home Page"""
    def __init__(self, driver):
        super().__init__(driver)

    def is_search_bar_visible(self):
        return self.wait.wait_for_element_visible(HomePageLocators.SEARCH_BAR, timeout=5) is not None

    def is_profile_icon_visible(self):
        print("[HomePage] Checking profile icon visibility")
        return self.wait.wait_for_element_visible(HomePageLocators.PROFILE_ICON, timeout=5) is not None
