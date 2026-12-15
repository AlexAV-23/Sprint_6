import allure

from urls import BASE_URL
from pages.base_page import BasePageSamocat
from pages.order_page import OrderPageSamocat
from locators.home_page_locators import HomePageSamocatLocators


class HomePageSamocat(HomePageSamocatLocators, BasePageSamocat):

    @allure.step("Открываем главную страницу")
    def open(self):
        self.open_url(BASE_URL)

    @allure.step("Нажимаем на вопрос «{question_text}»")
    def click_faq_question(self, question_text):
        self.click(self.loc(self.faq_question_button, question_text))

    @allure.step("Читаем текст ответа на вопрос «{question_text}»")
    def get_faq_answer(self, question_text):
        return self.get_text(self.loc(self.faq_answer, question_text))

    @allure.step("Нажимаем кнопку «Заказать» и переходим на первую форму заказа")
    def click_order_button(self, locator):
        self.click(locator)
        return OrderPageSamocat(self.get_driver())    
