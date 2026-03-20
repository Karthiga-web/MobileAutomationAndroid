from utils.helpers import click, send_keys, get_text, wait_for_element


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def do_click(self, locator, timeout=20):
        click(self.driver, locator, timeout)

    def do_send_keys(self, locator, value, timeout=20):
        send_keys(self.driver, locator, value, timeout)

    def do_get_text(self, locator, timeout=20):
        return get_text(self.driver, locator, timeout)

    def wait_for(self, locator, timeout=20):
        return wait_for_element(self.driver, locator, timeout)