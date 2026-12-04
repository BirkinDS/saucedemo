import pytest
import allure
from models.user import STANDARD_USER, LOCKED_OUT_USER
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@allure.epic("SauceDemo")
@allure.feature("Авторизация")
@pytest.mark.smoke
@allure.description("Проверяет вход стандартного пользователя и отображение каталога товаров.")
def test_successful_login(driver, base_url):
    with allure.step("Открыть страницу авторизации и войти"):
        inventory = LoginPage(driver).load(base_url).login(STANDARD_USER).load()
    with allure.step("Проверить открытие каталога"):
        assert inventory.text(inventory.TITLE) == "Products"

@allure.feature("Авторизация")
@allure.description("Проверяет, что заблокированный пользователь не может войти в систему.")
def test_locked_out_user_cannot_login(driver, base_url):
    page = LoginPage(driver).load(base_url)
    page.login(LOCKED_OUT_USER)
    assert "locked out" in page.login_error().lower()

@pytest.mark.parametrize("username,password", [
    ("", "secret_sauce"),
    ("standard_user", ""),
    ("", ""),
])
def test_login_requires_credentials(driver, base_url, username, password):
    page = LoginPage(driver).load(base_url)
    page.type(page.USERNAME, username)
    page.type(page.PASSWORD, password)
    page.click(page.LOGIN_BUTTON)
    assert "Username is required" in page.login_error() or "Password is required" in page.login_error()
