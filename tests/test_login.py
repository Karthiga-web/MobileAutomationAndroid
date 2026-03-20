import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.open_login_screen()
    login_page.login("bob@example.com", "10203040")

    assert products_page.is_products_page_displayed()


@pytest.mark.regression
def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.open_login_screen()
    login_page.login("wrong@example.com", "wrongpass")

    assert "incorrect" in login_page.get_error_message().lower()