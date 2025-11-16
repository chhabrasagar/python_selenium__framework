
import pytest
import logging
import os
from datetime import datetime
from utils.driver_factory import get_driver
from utils.config import Config
from pages.login_page import LoginPage

# Setup logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('test.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="class")
def setup(request):
    logger.info("Setting up driver...")
    driver = get_driver(browser=Config.BROWSER, headless=Config.HEADLESS)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    request.cls.driver = driver
    
    yield

    cls_markers = getattr(request.cls, "pytestmark", [])
    fn_markers = [m.name for m in request.node.iter_markers()]

    skip_logout = (
        "skip_logout" in fn_markers or
        any(m.name == "skip_logout" for m in cls_markers)
    )

    if skip_logout:
        logger.info("Logout skipped due to marker")
    else:
        try:
            LoginPage(driver).logout()
            logger.info("Logout successful")
        except Exception as e:
            logger.warning(f"Logout failed: {e}")

    logger.info("Tearing down driver...")
    driver.quit()


@pytest.fixture(scope="function")
def driver():
    """Function-level driver fixture"""
    logger.info("Setting up driver for function...")
    driver = get_driver(browser=Config.BROWSER, headless=Config.HEADLESS)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    
    yield driver
    
    logger.info("Tearing down driver for function...")
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture screenshot on test failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed and Config.SCREENSHOT_ON_FAILURE:
        if hasattr(item.cls, 'driver'):
            driver = item.cls.driver
            screenshot_dir = Config.SCREENSHOT_DIR
            
            # Create screenshot directory if it doesn't exist
            os.makedirs(screenshot_dir, exist_ok=True)
            
            # Generate screenshot filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace("::", "_")
            screenshot_path = os.path.join(screenshot_dir, f"{test_name}_{timestamp}.png")
            
            try:
                driver.save_screenshot(screenshot_path)
                logger.info(f"Screenshot saved: {screenshot_path}")
            except Exception as e:
                logger.error(f"Failed to save screenshot: {e}")


def pytest_configure(config):
    """Configure pytest markers"""
    config.addinivalue_line("markers", "smoke: run smoke tests")
    config.addinivalue_line("markers", "regression: run regression tests")
    config.addinivalue_line("markers", "login: login related tests")
