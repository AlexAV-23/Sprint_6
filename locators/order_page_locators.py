from selenium.webdriver.common.by import By


class OrderPageSamocatLocators:

    # локаторы первой формы "Для кого самокат"
    name_input = [By.XPATH, "//input[contains(@placeholder, 'Имя')]"]
    surname_input = [By.XPATH, "//input[contains(@placeholder, 'Фамилия')]"]
    address_input = [By.XPATH, "//input[contains(@placeholder, 'Адрес')]"]
    metro_input = [By.XPATH, "//input[contains(@placeholder, 'Станция метро')]"]
    # строка станции в открытом списке: шаблон с подстановкой названия
    metro_option = [By.XPATH,
        "//ul[contains(@class, 'select-search__options')]//li"
        "[normalize-space(.)='{}']",
    ]
    # внутренний элемент строки станции: обработчик наведения мыши висит на нём
    metro_option_inner = [By.XPATH, "./*"]
    phone_input = [By.XPATH, "//input[contains(@placeholder, 'Телефон')]"]
    # кнопка перехода ко второй форме
    next_button = [By.XPATH, "//div[contains(@class, 'Order_NextButton')]/button"]

    # локаторы второй формы "Про аренду"
    date_input = [By.XPATH, "//input[contains(@placeholder, 'Когда привезти самокат')]"]
    rental_dropdown = [By.CLASS_NAME, "Dropdown-control"]
    rental_option = [By.XPATH,
        "//div[contains(@class, 'Dropdown-root') and contains(@class, 'is-open')]"
        "/div[contains(@class, 'Dropdown-menu')]"
        "/div[contains(@class, 'Dropdown-option')][text()='{}']"
    ]
    color_label = [By.XPATH, "//label[@for='{}']"]
    comment_input = [By.XPATH, "//input[contains(@placeholder, 'Комментарий для курьера')]"]
    # кнопка "Заказать" внизу формы
    order_button = [By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]"
        "//button[contains(@class, 'Button_Middle') and text()='Заказать']"]

    # локаторы попапа подтверждения "Хотите оформить заказ?"
    order_confirm_modal = [By.XPATH, "//div[contains(@class, 'Order_Modal')]"]
    # кнопка подтвержения
    confirm_yes_button = [By.XPATH,
        "//div[contains(@class, 'Order_Modal')]"
        "//button[text()='Да']",
    ]

    # локаторы попапа "Заказ оформлен"
    order_success_modal = [By.XPATH, 
        "//div[contains(@class, 'Order_ModalHeader') and text()='Заказ оформлен']"]
    view_status_button = [By.XPATH, "//button[text()='Посмотреть статус']"]


