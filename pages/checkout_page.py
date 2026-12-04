from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

    def fill_information(self, data):
        self.type(self.FIRST_NAME, data.first_name)
        self.type(self.LAST_NAME, data.last_name)
        self.type(self.POSTAL_CODE, data.postal_code)
        return self

    def continue_checkout(self):
        self.click(self.CONTINUE)
        return self

    def finish(self):
        self.click(self.FINISH)
        return self

    def error_message(self):
        return self.text(self.ERROR)
