import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.parametrize("sort_value,expect_name_sorted,expect_price_sorted,reverse_name,reverse_price", [
    ("az",  True,  False, False, False),
    ("za",  True,  False, True,  False),
    ("lohi",False, True,  False, False),
    ("hilo",False, True,  False, True),
])
def test_sort_products(driver, sort_value, expect_name_sorted, expect_price_sorted, reverse_name, reverse_price):
    """商品排序校验"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)

    inv.sort_by(sort_value)

    if expect_name_sorted:
        assert inv.is_sorted_by_name(reverse=reverse_name), f"Name 未按 {sort_value} 排序"
    if expect_price_sorted:
        assert inv.is_sorted_by_price(reverse=reverse_price), f"价格 未按 {sort_value} 排序"