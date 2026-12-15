from selenium.webdriver.common.keys import Keys
import allure

from pages.base_page import BasePageSamocat
from locators.order_page_locators import OrderPageSamocatLocators


class OrderPageSamocat(OrderPageSamocatLocators, BasePageSamocat):

    # методы первой формы "Для кого самокат"
    def fill_name(self, value):
        self.fill(self.name_input, value)

    def fill_surname(self, value):
        self.fill(self.surname_input, value)

    def fill_address(self, value):
        self.fill(self.address_input, value)

    # опция выбирается на mousedown, поэтому клик через ActionChains по вложенному элементу
    # обычный click здесь не работает
    def fill_metro(self, station):
        self.fill(self.metro_input, station)
        option = self.find(self.loc(self.metro_option, station))
        inner = option.find_element(*self.metro_option_inner)
        self.action_click(inner)
        
    def fill_phone(self, value):
        self.fill(self.phone_input, value)

    @allure.step("Заполняем первую форму данными заказа")
    def fill_first_form(self, order_data):
        self.fill_name(order_data["name"])
        self.fill_surname(order_data["surname"])
        self.fill_address(order_data["address"])
        self.fill_metro(order_data["metro"])
        self.fill_phone(order_data["phone"])
        return self

    @allure.step("Переходим ко второй форме")
    def click_next(self):
        self.click(self.next_button)
        return self

    # методы второй формы "Про аренду"
    def fill_date(self):
        self.click(self.date_input)
        self.find(self.date_input).send_keys(Keys.ENTER)

    # период выбирается мышью: компонент слушает mousedown,
    # поэтому открываем список и кликаем через ActionChains в self.action_click
    def select_rental_period(self, period):
        # раскрыть список: полный цикл мыши по переключателю
        self.action_click(self.find_clickable(self.rental_dropdown))
        # выбрать опцию: обработчик на самой div.Dropdown-option, без вложенных тегов
        self.action_click(self.find_clickable(self.loc(self.rental_option, period)))

    def set_color(self, color):
        self.click(self.loc(self.color_label, color))

    def fill_comment(self, comment):
        self.fill(self.comment_input, comment)

    
    @allure.step("Заполняем вторую форму «Про аренду»")
    def fill_second_form(self, order_data):
        self.fill_date()
        self.select_rental_period(order_data["rental_period"])
        if order_data["color"]:
            self.set_color(order_data["color"])
        self.fill_comment(order_data["comment"])
        return self
    
    @allure.step("Нажимаем «Заказать» и подтверждаем заказ")
    def click_order(self):
        self.click(self.order_button)
        return self

    # методы попапа подтверждения "Хотите оформить заказ?"
    def is_confirm_modal_visible(self):
        self.find_visible(self.order_confirm_modal)
        return True

    @allure.step("Подтверждаем заказ кнопкой «Да»")
    def confirm_order(self):
        self.is_confirm_modal_visible()
        self.click(self.confirm_yes_button)
        return self

    # методы попапа "Заказ оформлен"
    @allure.step("Проверяем появление попапа «Заказ оформлен»")
    def is_order_success_popup_visible(self):
        self.find_visible(self.order_success_modal)
        return True

    # выход из попапа "Заказ оформлен" на страницу статуса заказа
    @allure.step("Переход к статусу заказа")
    def view_order_status(self):
        self.click(self.view_status_button)
        self.wait_url_contains("/track")
        return self
    


