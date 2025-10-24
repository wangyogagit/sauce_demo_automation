from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT   = (By.ID, "user-name")
    PASSWORD_INPUT   = (By.ID, "password")
    LOGIN_BUTTON     = (By.ID, "login-button")
    ERROR_MESSAGE    = (By.CSS_SELECTOR, "[data-test='error']")   # ← 新增

    def login(self, username: str, password: str):
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

        # 只对成功用户等跳转
        if username != "locked_out_user":
            WebDriverWait(self.driver, 10).until(
                EC.url_contains("inventory")
            )

    def get_error_text(self) -> str:
        """返回页面顶部红色错误提示文本"""
        return self.find_element(self.ERROR_MESSAGE).text