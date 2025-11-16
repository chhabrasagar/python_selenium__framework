import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage


@pytest.mark.smoke
@pytest.mark.usefixtures("setup")
class TestLoginPositive:

    def test_valid_login(self):
        """Verify login succeeds with valid credentials."""
        page = LoginPage(self.driver)
        page.load()
        page.enter_email("maunuhabrebra-4515@yopmail.com")
        page.enter_password("vT@estPass")
        page.click_login()
        assert "facebook" in self.driver.title.lower() \
            or "home" in self.driver.current_url.lower(), \
            f"Login did not succeed. Current URL: {self.driver.current_url}"

    def test_homepage_search_bar_visible(self):
        """Verify search bar is visible on homepage after login."""
        home = HomePage(self.driver)
        assert home.is_search_bar_visible(), "Search bar not visible on homepage"

    def test_homepage_profile_icon_visible(self):
        """Verify profile icon is visible on homepage after login."""
        home = HomePage(self.driver)
        assert home.is_profile_icon_visible(), "Profile icon not visible on homepage"
