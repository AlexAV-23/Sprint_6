import pytest
import allure

from data import FAQ_QA
from pages.home_page import HomePageSamocat


@allure.feature("Выпадающий список «Вопросы о важном»")
class TestFaq:

    @allure.description(
        "Проверка открытия соответствующего текста " \
        "выпадающего списка «Вопросы о важном». " \
        "Проверяем, что при нажатии на стрелочку (вопрос)" \
        " списка открывается панель с соответствующим текстом ответа. " \
        "Тест параметризован списком FAQ_QA из data.py")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.parametrize(
        "faq",
        FAQ_QA,
        ids=[item["question"] for item in FAQ_QA],
    )
    def test_faq_opens_correct_answer(self, driver, faq):
        home_page = HomePageSamocat(driver)
        home_page.open()

        home_page.click_faq_question(faq["question"])
        answer_from_page = home_page.get_faq_answer(faq["question"])

        assert answer_from_page == faq["answer"]
