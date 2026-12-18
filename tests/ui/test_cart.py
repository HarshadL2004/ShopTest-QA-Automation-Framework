import allure
import pytest

from src.ui.pages.home_page import HomePage
from src.ui.pages.product_page import ProductPage
from src.ui.pages.cart_page import CartPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@allure.description("Adding a displayed product updates the cart item count.")
@pytest.mark.smoke
def test_add_product_to_cart_increases_cart_counter(driver, ui_base_url):
    home_page = HomePage(driver, ui_base_url)
    home_page.load()
    home_page.open_first_product()

    product_page = ProductPage(driver, ui_base_url)
    product_page.add_to_cart()

    assert product_page.get_cart_quantity() == "1"


@allure.description("Changing a cart quantity updates the displayed quantity and total.")
def test_updating_quantity_recalculates_cart_total(driver, ui_base_url):
    home_page = HomePage(driver, ui_base_url)
    home_page.load()
    home_page.open_first_product()

    product_page = ProductPage(driver, ui_base_url)
    product_page.add_to_cart()
    product_page.go_to_cart()

    cart_page = CartPage(driver, ui_base_url)
    total_before = cart_page.get_total()
    cart_page.set_quantity(3)

    cart_page.wait.until(lambda d: cart_page.get_quantity() == "3")
    cart_page.wait.until(lambda d: cart_page.get_total() != total_before)
    total_after = cart_page.get_total()

    assert cart_page.get_quantity() == "3"
    assert total_after != total_before