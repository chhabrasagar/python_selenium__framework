import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage

@pytest.mark.regression
@pytest.mark.usefixtures("setup")
@pytest.mark.skip_logout
class TestLoginNegative:

    def test_invalid_login(self):
        """Verify login fails with invalid credentials."""
        page = LoginPage(self.driver)
        page.load()
        page.enter_email("wrongemail@gmail.com")
        page.enter_password("wrongpass")
        page.click_login()
        error_message = page.get_error_message(timeout=5).lower()
        expected_keywords = ["wrong", "invalid", "incorrect", "entered"]
        assert error_message, "No error message found after invalid login attempt."
        assert any(word in error_message for word in expected_keywords), \
            f"Error text did not match expected pattern. Actual: '{error_message}'"
        assert "login" in self.driver.current_url.lower(), \
            f"Expected to stay on login page. Current URL: {self.driver.current_url}"

    def test_blank_email(self):
        """Verify error on blank email and valid password."""
        page = LoginPage(self.driver)
        page.load()
        page.enter_email("")
        page.enter_password("vT@estPass")
        page.click_login()
        error_message = page.get_error_message(timeout=5).lower()
        assert error_message, "No error message for blank email."
        assert "email" in error_message or "required" in error_message

    def test_blank_password(self):
        """Verify error on valid email and blank password."""
        page = LoginPage(self.driver)
        page.load()
        page.enter_email("maunuhabrebra-4515@yopmail.com")
        page.enter_password("")
        page.click_login()
        error_message = page.get_error_message(timeout=5).lower()
        assert error_message, "No error message for blank password."
        assert "password" in error_message or "required" in error_message

    def test_blank_email_and_password(self):
        """Verify error on blank email and blank password."""
        page = LoginPage(self.driver)
        page.load()
        page.enter_email("")
        page.enter_password("")
        page.click_login()
        error_message = page.get_error_message(timeout=5).lower()
        assert error_message, "No error message for blank email and password."
        assert "email" in error_message or "password" in error_message or "required" in error_message