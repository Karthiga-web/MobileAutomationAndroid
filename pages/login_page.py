from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class LoginPage(BasePage):
    OPEN_MENU = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    MENU_LOGIN = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")
    USERNAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    PASSWORD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Tap to login with given credentials")
    ERROR_MESSAGE = (AppiumBy.XPATH, "//*[contains(@text,'incorrect') or contains(@text,'provided')]")

    def open_login_screen(self):
        self.wait_for(self.OPEN_MENU, 30)
        self.do_click(self.OPEN_MENU)
        self.do_click(self.MENU_LOGIN)

    def login(self, username: str, password: str):
        self.wait_for(self.USERNAME, 30)
        self.do_send_keys(self.USERNAME, username)
        self.do_send_keys(self.PASSWORD, password)
        self.do_click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.do_get_text(self.ERROR_MESSAGE)