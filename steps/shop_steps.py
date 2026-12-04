import allure

from models.product import Product
from pages.login_page import LoginPage
from models.user import User


class ShopSteps:
    """Слой бизнес-действий, скрывающий последовательности действий на страницах."""

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    @allure.step("Авторизоваться пользователем {user.username}")
    def login_as(self, user: User):
        return LoginPage(self.driver).load(self.base_url).login(user).load()

    @allure.step("Добавить товар {product_id} в корзину")
    def add_product_to_cart(self, inventory_page, product_id: str) -> Product:
        from selenium.webdriver.common.by import By

        card = self.driver.find_element(
            By.ID, f"add-to-cart-{product_id}"
        ).find_element(By.XPATH, "./ancestor::div[@class='inventory_item']")
        product = Product(
            name=card.find_element(By.CLASS_NAME, "inventory_item_name").text,
            price=card.find_element(By.CLASS_NAME, "inventory_item_price").text,
        )
        inventory_page.add_product(product_id)
        return product

    @allure.step("Открыть корзину")
    def open_cart(self, inventory_page):
        return inventory_page.open_cart().load()
