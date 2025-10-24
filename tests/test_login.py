import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("username,password,expected", [
    ("standard_user", "secret_sauce", True),
    ("locked_out_user", "secret_sauce", False),
])
def test_login(driver, username, password, expected):
    login_page = LoginPage(driver)
    login_page.login(username, password)

    if expected:
        assert "inventory" in driver.current_url
    else:
        assert "inventory" not in driver.current_url
        assert "Sorry, this user has been locked out" in login_page.get_error_text()