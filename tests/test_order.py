import pytest
import allure

from data import ORDER_DATA
from pages.home_page import HomePageSamocat
from urls import BASE_URL, DZEN_PAGE


@allure.feature("Заказ самоката")
class TestOrderFlow:

    @allure.description(
        "Проверка позитивного сценария заказа самоката. " \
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
    def test_order_positive_scenario_success(self, driver, order_button, order_data):
        home_page = HomePageSamocat(driver)
        home_page.open()

        order_page = home_page.click_order_button(order_button)

        order_page.fill_first_form(order_data)
        order_page.click_next()
        order_page.fill_second_form(order_data)
        order_page.click_order().confirm_order()

        assert order_page.is_order_success_popup_visible()

    @allure.description(
        "Проверка навигации сценария: после оформления заказа и перехода на страницу "
        "статуса клик по логотипу «Самоката» возвращает на главную страницу")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_scooter_logo_returns_to_home_success(self, order_created):
        order_page = order_created[1]
        order_page.view_order_status()
        order_page.click_and_wait_url(order_page.scooter_logo, BASE_URL)

        assert order_page.current_url_contains(BASE_URL)

    @allure.description(
        "Проверка навигации сценария: клик по логотипу Яндекса открывает "
        "через редирект главную страницу Дзена в новом окне")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_yandex_logo_opens_dzen_in_new_window_success(self, order_created):
        home_page, order_page = order_created

        order_page.view_order_status()
        order_page.click_and_wait_url(order_page.scooter_logo, BASE_URL)
        home_page.click_and_switch_to_new_window(home_page.yandex_logo)
        home_page.wait_url_contains(DZEN_PAGE)

        assert home_page.current_url_contains(DZEN_PAGE)
