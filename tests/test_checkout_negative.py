import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_empty_cart(driver):
    """异常场景：空购物车直接结账→应出现完成文案"""
    LoginPage(driver).login("standard_user", "secret_sauce")

    cart = CartPage(driver)
    cart.goto_cart()          # 进入购物车
    cart.goto_checkout()      # 点击 Checkout

    checkout = CheckoutPage(driver)
    checkout.fill_information("Empty", "Cart", "00000")
    checkout.finish_checkout()

    # 断言出现完成页文案
    assert "Thank you for your order" in checkout.get_success_text()