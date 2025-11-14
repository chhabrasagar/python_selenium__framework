import pytest
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.usefixtures("setup")
class TestLoginNegative:

    def test_invalid_login(self):
        """Verify login fails with invalid credentials."""

        page = LoginPage(self.driver)
        page.load()

        # Enter invalid data
        page.enter_email("wrongemail@gmail.com")
        page.enter_password("wrongpass")
        page.click_login()

        # Get the error text
        error_message = page.get_error_message(timeout=5).lower()

        # Expected keywords in error message
        expected_keywords = [
            "wrong", 
            "invalid", 
            "incorrect", 
            "entered"
        ]

        # 1. Error should appear
        assert error_message, "No error message found after invalid login attempt."

        # 2. Error should match some known pattern
        assert any(word in error_message for word in expected_keywords), \
            f"Error text did not match expected pattern. Actual: '{error_message}'"

        # 3. Verify user is still on login screen
        assert "login" in self.driver.current_url.lower(), \
            f"Expected to stay on login page. Current URL: {self.driver.current_url}"
