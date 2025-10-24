import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_logout_flow(driver):
    """登录后登出→回到登录页"""
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.logout()

    assert "index.html" in driver.current_url or driver.current_url.endswith("/")