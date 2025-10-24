import pytest
from utils.yaml_reader import read
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# 读取 YAML 数据
yaml_data = read("data/checkout_error.yaml")["cases"]


@pytest.mark.parametrize("data", yaml_data)
def test_checkout_error_yaml(driver, data):
    """YAML 数据驱动：多组异常支付信息→对应错误提示"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.add_first_product_to_cart()
    inv.goto_cart()
    cart = CartPage(driver)
    cart.goto_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_information(data["first"], data["last"], data["zip"])
    checkout.fill_information("", "", "")   # 触发错误
    checkout.fill_information(data["first"], data["last"], data["zip"])

    assert data["expected"] in checkout.get_error_text()
    assert "checkout-step-one" in driver.current_url