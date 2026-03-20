from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
    ADDRESS_1 = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
    CITY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
    ZIP = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
    COUNTRY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
    TO_PAYMENT = (AppiumBy.ACCESSIBILITY_ID, "Saves user info for checkout")

    CARD_NUMBER = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    CARD_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    EXPIRATION = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
    SECURITY_CODE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")
    REVIEW_ORDER = (AppiumBy.ACCESSIBILITY_ID, "Saves payment info and launches screen to review checkout data")
    PLACE_ORDER = (AppiumBy.ACCESSIBILITY_ID, "Completes the process of checkout")
    THANK_YOU = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/thankYouTV")

    def fill_shipping_info(self, full_name, address, city, zip_code, country):
        self.wait_for(self.FULL_NAME, 30)
        self.do_send_keys(self.FULL_NAME, full_name)
        self.do_send_keys(self.ADDRESS_1, address)
        self.do_send_keys(self.CITY, city)
        self.do_send_keys(self.ZIP, zip_code)
        self.do_send_keys(self.COUNTRY, country)
        self.do_click(self.TO_PAYMENT)

    def fill_payment_info(self, card_name, card_number, expiration, cvv):
        self.wait_for(self.CARD_NAME, 30)
        self.do_send_keys(self.CARD_NAME, card_name)
        self.do_send_keys(self.CARD_NUMBER, card_number)
        self.do_send_keys(self.EXPIRATION, expiration)
        self.do_send_keys(self.SECURITY_CODE, cvv)
        self.do_click(self.REVIEW_ORDER)
        self.do_click(self.PLACE_ORDER)

    def is_order_successful(self):
        self.wait_for(self.THANK_YOU, 30)
        return self.wait_for(self.THANK_YOU).is_displayed()