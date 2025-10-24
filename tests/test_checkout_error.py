import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_missing_first_name_error(driver):
    """异常场景：结账时不填写 First Name→应提示错误"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.add_first_product_to_cart()
    inv.goto_cart()
    cart = CartPage(driver)
    cart.goto_checkout()

    checkout = CheckoutPage(driver)
    # 故意留空 First Name
    checkout.fill_information("", "Robot", "12345")

    # 断言错误提示 & 仍在结账页
    assert "First Name is required" in checkout.get_error_text()
    assert "checkout-step-one" in driver.current_url