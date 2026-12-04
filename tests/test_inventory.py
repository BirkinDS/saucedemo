import pytest
import allure
from models.user import STANDARD_USER
from pages.login_page import LoginPage

@pytest.fixture
def inventory(driver, base_url):
    return LoginPage(driver).load(base_url).login(STANDARD_USER).load()

@allure.feature("Каталог")
@allure.description("Проверяет, что каталог содержит шесть доступных товаров.")
def test_inventory_contains_six_products(inventory):
    assert inventory.item_count() == 6

@pytest.mark.parametrize("sort_value,first_product", [
    ("az", "Sauce Labs Backpack"),
    ("za", "Test.allTheThings() T-Shirt (Red)"),
])
def test_inventory_sorting(inventory, sort_value, first_product):
    inventory.sort_by(sort_value)
    assert inventory.product_names()[0] == first_product

def test_add_product_updates_cart_badge(inventory):
    inventory.add_product("sauce-labs-backpack")
    assert inventory.cart_badge() == "1"
