from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    """商品列表页"""
    PRODUCT_NAME_LABLE  = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE_LABLE = (By.CLASS_NAME, "inventory_item_price")
    SORT_SELECT         = (By.CLASS_NAME, "product_sort_container")
    INVENTORY_ITEM      = (By.CLASS_NAME, "inventory_item")

    def get_all_product_names(self):
        return [el.text for el in self.find_elements(self.PRODUCT_NAME_LABLE)]

    def get_all_prices(self):
        return [float(el.text.replace("$", "")) for el in self.find_elements(self.PRODUCT_PRICE_LABLE)]

    def sort_by(self, value: str):
        """value: 'az' 'za' 'lohi' 'hilo' """
        from selenium.webdriver.support.ui import Select
        sort_sel = Select(self.find_element(self.SORT_SELECT))
        sort_sel.select_by_value(value)

    def is_sorted_by_name(self, reverse=False) -> bool:
        names = self.get_all_product_names()
        return names == sorted(names, reverse=reverse)

    def is_sorted_by_price(self, reverse=False) -> bool:
        prices = self.get_all_prices()
        return prices == sorted(prices, reverse=reverse)

    def add_first_product_to_cart(self):
        """点击第一个商品的 Add to cart 按钮"""
        from selenium.webdriver.common.by import By
        add_btn = (By.CSS_SELECTOR, ".inventory_item:first-child button[data-test*='add-to-cart']")
        self.click(add_btn)

    def goto_cart(self):
        """点击右上角购物车图标"""
        from selenium.webdriver.common.by import By
        self.click((By.CLASS_NAME, "shopping_cart_link"))

    def logout(self):
        """打开侧边菜单→点击 Logout"""
        from selenium.webdriver.common.by import By
        self.click((By.ID, "react-burger-menu-btn"))          # ☰
        self.click((By.ID, "logout_sidebar_link"))            # Logout