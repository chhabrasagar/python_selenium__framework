from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging

logger = logging.getLogger(__name__)


class WaitHelper:
    """Helper class for explicit waits"""
    
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    
    def wait_for_element(self, locator, timeout=None):
        """Wait for element to be present"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.presence_of_element_located(locator))
            return element
        except TimeoutException:
            logger.error(f"Element not found: {locator}")
            raise
    
    def wait_for_element_visible(self, locator, timeout=None):
        """Wait for element to be visible"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            logger.error(f"Element not visible: {locator}")
            raise
    
    def wait_for_element_clickable(self, locator, timeout=None):
        """Wait for element to be clickable"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.element_to_be_clickable(locator))
            return element
        except TimeoutException:
            logger.error(f"Element not clickable: {locator}")
            raise
    
    def wait_for_text_in_element(self, locator, text, timeout=None):
        """Wait for text to be present in element"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.text_to_be_present_in_element(locator, text))
            return element
        except TimeoutException:
            logger.error(f"Text '{text}' not found in element: {locator}")
            raise
    
    def wait_for_any_element_visible(self, locators, timeout=None):
        """
        Generic helper function to wait for any one of multiple elements to be visible
        
        Args:
            locators: List of tuples (By, locator_string) to check
            timeout: Optional timeout (uses default if not provided)
        
        Returns:
            WebElement: First visible element found, or None if none found
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        for locator in locators:
            try:
                element = wait.until(EC.visibility_of_element_located(locator))
                return element
            except TimeoutException:
                continue
        return None
    
    def get_element_text_safe(self, locator, timeout=None):
        """
        Generic helper function to safely get text from element
        
        Args:
            locator: Tuple (By, locator_string) for the element
            timeout: Optional timeout (uses default if not provided)
        
        Returns:
            str: Element text or empty string if not found
        """
        try:
            element = self.wait_for_element_visible(locator, timeout=timeout)
            return element.text.strip()
        except Exception as e:
            logger.warning(f"Could not get text from element {locator}: {e}")
            return ""

