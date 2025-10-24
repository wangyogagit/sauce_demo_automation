import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_full_checkout_flow(driver):
    """完整结账：登录→加车→购物车→checkout→填写信息→finish→断言成功"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.add_first_product_to_cart()
    inv.goto_cart()

    cart = CartPage(driver)
    cart.goto_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_information("Sauce", "Robot", 12345)
    checkout.finish_checkout()

    assert "Thank you for your order" in checkout.get_success_text()