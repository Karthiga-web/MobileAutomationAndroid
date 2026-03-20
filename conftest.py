import pytest
from utils.driver_factory import create_driver
from utils.screenshot import take_screenshot
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.fixture(scope="function")
def driver():
    logger.info("Starting Appium driver")
    driver = create_driver()
    yield driver
    logger.info("Quitting Appium driver")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            path = take_screenshot(driver, item.name)
            logger.error(f"Test failed. Screenshot saved: {path}")