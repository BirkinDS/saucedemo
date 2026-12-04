import allure
from models.user import STANDARD_USER
from models.checkout_data import STANDARD_CHECKOUT
from pages.login_page import LoginPage

@allure.feature("Оформление заказа")
def test_checkout_success(driver, base_url):
    inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    inventory.add_product("sauce-labs-backpack")
    checkout = inventory.open_cart().checkout()
    checkout.fill_information(STANDARD_CHECKOUT).continue_checkout()
    assert "Total:" in checkout.text(checkout.SUMMARY_TOTAL)
    checkout.finish()
    assert checkout.text(checkout.COMPLETE_HEADER) == "Thank you for your order!"

def test_checkout_requires_first_name(driver, base_url):
    inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    inventory.add_product("sauce-labs-backpack")
    checkout = inventory.open_cart().checkout()
    checkout.type(checkout.LAST_NAME, "Birkin")
    checkout.type(checkout.POSTAL_CODE, "127566")
    checkout.continue_checkout()
    assert "First Name is required" in checkout.error_message()
