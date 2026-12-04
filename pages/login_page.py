from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage

class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def load(self, base_url):
        self.open(base_url)
        self.wait.until(lambda driver: "saucedemo.com" in driver.current_url)
        self.wait.until(lambda driver: self.is_visible(self.USERNAME))
        return self

    def login(self, user):
        self.type(self.USERNAME, user.username)
        self.type(self.PASSWORD, user.password)
        self.click(self.LOGIN_BUTTON)
        return InventoryPage(self.driver)

    def login_error(self):
        return self.text(self.ERROR)
