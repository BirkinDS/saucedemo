import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from config.settings import BASE_URL, BROWSER, HEADLESS

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def driver(request):
    if BROWSER == "firefox":
        options = FirefoxOptions()
        if HEADLESS:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)
    else:
        options = Options()
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-notifications")
        if HEADLESS:
            options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)

    browser.set_window_size(1440, 1000)
    browser.implicitly_wait(0)
    yield browser

    if request.node.rep_call and request.node.rep_call.failed:
        allure.attach(
            browser.get_screenshot_as_png(),
            name=f"{request.node.name}_failure",
            attachment_type=allure.attachment_type.PNG,
        )
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
