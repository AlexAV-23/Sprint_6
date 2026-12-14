from selenium.webdriver.common.by import By
import allure

from urls import BASE_URL
from pages.base_page import BasePageSamocat
from pages.order_page import OrderPageSamocat


class HomePageSamocat(BasePageSamocat):

    # кнопка конкретного вопроса аккордеона
    faq_question_button = [By.XPATH,
        '//div[@data-accordion-component="AccordionItemButton"]'
        '[contains(text(), "{}")]',
    ]

    # текст ответа в панели того же вопроса
    faq_answer = [By.XPATH,
        '//div[@data-accordion-component="AccordionItemButton"]'
        '[contains(text(), "{}")]'
        '/ancestor::div[@data-accordion-component="AccordionItem"]'
        '/div[@data-accordion-component="AccordionItemPanel"]/p',
    ]

    order_button_header = [By.XPATH,
        "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']",
    ]
    order_button_finish = [By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']",
    ]

    @allure.step("Открываем главную страницу")
    def open(self):
        self.driver.get(BASE_URL)

    @allure.step("Нажимаем на вопрос «{question_text}»")
    def click_faq_question(self, question_text):
        self.click(self.loc(self.faq_question_button, question_text))

    @allure.step("Читаем текст ответа на вопрос «{question_text}»")
    def get_faq_answer(self, question_text):
        return self.get_text(self.loc(self.faq_answer, question_text))

    @allure.step("Нажимаем кнопку «Заказать»")
    def click_order_button(self, locator):
        self.click(locator)
        return OrderPageSamocat(self.driver)    
