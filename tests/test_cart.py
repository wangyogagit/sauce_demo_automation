import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_add_first_product_to_cart(driver):
    """加购物车流程：标准用户登录→加第一件商品→验证购物车数量&商品名"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)

    # 加购物车
    inv.add_first_product_to_cart()
    # 进入购物车页
    inv.goto_cart()

    cart = CartPage(driver)
    assert cart.get_cart_count() == 1, "购物车数量应为 1"
    assert len(cart.get_cart_product_names()) == 1, "购物车应存在商品"