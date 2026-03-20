import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
def test_checkout_flow(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    products_page.add_first_product_to_cart()
    products_page.open_cart()
    cart_page.proceed_to_checkout()
    login_page.login("bob@example.com", "10203040")
    checkout_page.fill_shipping_info(
        "Ram Kumar",
        "123 Main Street",
        "Fremont",
        "94536",
        "United States"
    )

    checkout_page.fill_payment_info(
        "Ram Kumar",
        "4111111111111111",
        "03/30",
        "123"
    )

    assert checkout_page.is_order_successful()