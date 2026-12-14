import pytest
import allure
from selenium import webdriver


FIREFOX_BINARY = "/snap/firefox/current/usr/lib/firefox/firefox"


@pytest.fixture
def driver():
    # setup до yield
    options = webdriver.FirefoxOptions()
    options.binary_location = FIREFOX_BINARY
    options.add_argument("--headless")
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    driver = webdriver.Firefox(options=options)
    yield driver

    # teardown после yield
    driver.quit()

# скриншот при падении в Allure-отчёт
@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    rep = yield
    if rep.when == "call" and rep.failed:
        driver = item.funcargs["driver"]
        allure.attach(
            driver.get_screenshot_as_png(),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
    return rep