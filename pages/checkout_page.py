from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """结账信息填写 & 完成页"""
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT  = (By.ID, "last-name")
    ZIP_INPUT        = (By.ID, "postal-code")
    CONTINUE_BTN     = (By.ID, "continue")
    FINISH_BTN       = (By.ID, "finish")

    # 完成页元素
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT   = (By.CLASS_NAME, "complete-text")

    def fill_information(self, first: str, last: str, zip_code: str):
        self.send_keys(self.FIRST_NAME_INPUT, first)
        self.send_keys(self.LAST_NAME_INPUT, last)
        self.send_keys(self.ZIP_INPUT, zip_code)
        self.click(self.CONTINUE_BTN)

    def finish_checkout(self):
        self.click(self.FINISH_BTN)

    def get_success_text(self) -> str:
        """返回完成页主标题文案"""
        return self.find_element(self.COMPLETE_HEADER).text

    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def get_error_text(self) -> str:
        """返回页面顶部红色错误提示"""
        return self.find_element(self.ERROR_MESSAGE).text

    