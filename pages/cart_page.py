from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    PROCEED_TO_CHECKOUT = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")

    def is_cart_displayed(self):
        return self.wait_for(self.CART_TITLE).is_displayed()

    def proceed_to_checkout(self):
        self.wait_for(self.PROCEED_TO_CHECKOUT, 30)
        self.do_click(self.PROCEED_TO_CHECKOUT)