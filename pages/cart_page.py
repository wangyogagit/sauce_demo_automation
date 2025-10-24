from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    CART_BADGE      = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ITEM_NAME  = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTON   = (By.CSS_SELECTOR, "[data-test*='remove']")

    def get_cart_count(self) -> int:
        badges = self.find_elements(self.CART_BADGE, timeout=3)
        return int(badges[0].text) if badges else 0

    def get_cart_product_names(self):
        return [el.text for el in self.find_elements(self.CART_ITEM_NAME)]

    def goto_checkout(self):
        self.click((By.ID, "checkout"))

    def goto_cart(self):
        """点击右上角购物车图标"""
        self.click((By.CLASS_NAME, "shopping_cart_link"))