from appium import webdriver
from appium.options.android import UiAutomator2Options
from config.desired_caps import get_android_caps, get_server_url


def create_driver():
    caps = get_android_caps()
    options = UiAutomator2Options().load_capabilities(caps)
    driver = webdriver.Remote(get_server_url(), options=options)
    driver.implicitly_wait(5)
    return driver