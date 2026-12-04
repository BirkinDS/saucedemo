from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def load(self):
        self.wait.until(
            EC.text_to_be_present_in_element(self.TITLE, "Your Cart")
        )
        return self

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def item_names(self):
        return [
            element.text
            for element in self.driver.find_elements(
                By.CLASS_NAME, "inventory_item_name"
            )
        ]

    def checkout(self):
        self.click(self.CHECKOUT)
        return CheckoutPage(self.driver)
