import pytest
import allure
from selenium import webdriver

from pages.home_page import HomePageSamocat
from data import ORDER_DATA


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

@pytest.fixture
@allure.step("Шаг прохождения флоу заказа сценария")
def order_created(driver):
    """Оформленный заказ: попап «Заказ оформлен» уже на экране.

    Общее состояние для атомарных проверок логотипов: каждый тест
    начинает с одного и того же момента флоу."""
    home_page = HomePageSamocat(driver)
    home_page.open()
    order_page = home_page.click_order_button(HomePageSamocat.order_button_header)
    order_page.fill_first_form(ORDER_DATA[0])
    order_page.click_next()
    order_page.fill_second_form(ORDER_DATA[0])
    order_page.click_order().confirm_order()
    return home_page, order_page
