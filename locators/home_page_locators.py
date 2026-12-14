from selenium.webdriver.common.by import By


class HomePageSamocatLocators:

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
    