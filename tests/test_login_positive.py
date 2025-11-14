import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.usefixtures("setup")
class TestLoginPositive:

    def test_valid_login(self):
        """Verify login succeeds with valid credentials."""

        page = LoginPage(self.driver)
        page.load()

        page.enter_email("toiyegapafe-1829@yopmail.com")
        page.enter_password("vT@estPass")
        page.click_login()

        # Basic success check (title or redirect)
        assert "facebook" in self.driver.title.lower() \
            or "home" in self.driver.current_url.lower(), \
            f"Login did not succeed. Current URL: {self.driver.current_url}"
