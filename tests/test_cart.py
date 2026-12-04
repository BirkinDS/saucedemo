import allure
from models.user import STANDARD_USER
from pages.login_page import LoginPage

@allure.feature("Корзина")
def test_added_product_is_correct_in_cart(driver, base_url):
    inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    inventory.add_product("sauce-labs-backpack")
    cart = inventory.open_cart().load()
    assert cart.item_count() == 1
    assert cart.item_names() == ["Sauce Labs Backpack"]

def test_remove_product_from_cart(driver, base_url):
    inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    inventory.add_product("sauce-labs-backpack")
    cart = inventory.open_cart().load()
    cart.driver.find_element("id", "remove-sauce-labs-backpack").click()
    assert cart.item_count() == 0

def test_cart_is_empty_initially(driver, base_url):
    inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    cart = inventory.open_cart().load()
    assert cart.item_count() == 0
