import pytest
import allure

from data import ORDER_DATA
from pages.home_page import HomePageSamocat
from urls import BASE_URL, DZEN_PAGE


@allure.feature("Заказ самоката")
class TestOrderFlow:

    @allure.description(
        "Проверка полного позитивного флоу заказа самоката. " \
        "Тест параметризован парами «точка входа × набор данных»:" \
        " кнопка «Заказать» вверху страницы с набором 1 и кнопка внизу страницы с набором 2. " \
        "Сценарий общий, каждая точка входа проверяется один раз")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "order_button, order_data",
        [
            (HomePageSamocat.order_button_header, ORDER_DATA[0]),
            (HomePageSamocat.order_button_finish, ORDER_DATA[1]),
        ],
        ids=["верхняя кнопка, набор 1", "нижняя кнопка, набор 2"],
    )
    def test_order_positive_scenario(self, driver, order_button, order_data):
        home_page = HomePageSamocat(driver)
        home_page.open()

        order_page = home_page.click_order_button(order_button)

        order_page.fill_first_form(order_data)
        order_page.click_next()
        order_page.fill_second_form(order_data)
        order_page.click_order().confirm_order()

        assert order_page.is_order_success_popup_visible()

        # проверка flow через WebDriverWait
        order_page.view_order_status()
        order_page.click_and_wait_url(order_page.scooter_logo, BASE_URL)
        home_page.click_and_switch_to_new_window(home_page.yandex_logo)
        home_page.wait_url_contains(DZEN_PAGE)
        # окончание флоу: оказались на Дзене в новой вкладке
        assert home_page.current_url_contains(DZEN_PAGE)
