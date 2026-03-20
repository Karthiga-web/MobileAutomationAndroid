from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    PRODUCTS_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    FIRST_PRODUCT = (AppiumBy.XPATH, "(//android.widget.ImageView[@content-desc='Product Image'])[1]")
    ADD_TO_CART = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartBt")
    CART_BADGE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")

    def is_products_page_displayed(self):
        return self.wait_for(self.PRODUCTS_TITLE).is_displayed()

    def open_first_product(self):
        self.wait_for(self.FIRST_PRODUCT, 30)
        self.do_click(self.FIRST_PRODUCT,30)

    def add_first_product_to_cart(self):
        self.open_first_product()
        self.wait_for(self.ADD_TO_CART, 30)
        self.do_click(self.ADD_TO_CART)

    def open_cart(self):
        self.wait_for(self.CART_BADGE, 30)
        self.do_click(self.CART_BADGE)