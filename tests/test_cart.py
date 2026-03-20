import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_add_item_to_cart(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)

    # login_page.open_login_screen()
    # login_page.login("bob@example.com", "10203040")
    products_page.is_products_page_displayed()
    products_page.add_first_product_to_cart()
    products_page.open_cart()

    assert cart_page.is_cart_displayed()