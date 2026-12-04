from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.cart_page import CartPage

class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT = (By.CLASS_NAME, "product_sort_container")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def load(self):
        self.wait.until(lambda driver: self.is_visible(self.TITLE))
        assert self.text(self.TITLE) == "Products"
        return self

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def product_names(self):
        return [e.text for e in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")]

    def add_product(self, product_id):
        self.click((By.ID, f"add-to-cart-{product_id}"))
        return self

    def remove_product(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))
        return self

    def cart_badge(self):
        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return badges[0].text if badges else None

    def open_cart(self):
        self.click(self.CART_LINK)
        return CartPage(self.driver)

    def sort_by(self, value):
        from selenium.webdriver.support.ui import Select
        Select(self.find(self.SORT)).select_by_value(value)
        return self

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)
        return self
