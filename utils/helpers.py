from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_for_element(driver, locator, timeout=20):
    try:
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    except Exception as e:
        print(f"Failed locator: {locator}")
        raise e


def click(driver, locator, timeout=20):
    element = wait_for_element(driver, locator, timeout)
    element.click()


def send_keys(driver, locator, value, timeout=20):
    element = wait_for_element(driver, locator, timeout)
    element.clear()
    element.send_keys(value)


def get_text(driver, locator, timeout=20):
    element = wait_for_element(driver, locator, timeout)
    return element.text