from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import allure

from data import TIMEOUT
from locators.base_page_locators import BasePageSamocatLocators


class BasePageSamocat(BasePageSamocatLocators):

    def __init__(self, driver):
        self.driver = driver

    # переход на страницу по URL: единственное место в проекте с driver.get
    def open_url(self, url):
        self.driver.get(url)

    # доступ к драйверу для переходов между страницами
    def get_driver(self):
        return self.driver

    def find(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(
            expected_conditions.presence_of_element_located(locator),
            message=f"Не дождались элемента {locator}",
        )

    def find_visible(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(
            expected_conditions.visibility_of_element_located(locator),
            message=f"Не дождались видимости элемента {locator}",
        )

    def find_clickable(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(
            expected_conditions.element_to_be_clickable(locator),
            message=f"Не дождались кликабельности элемента {locator}",
        )

    def scroll_to(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def click(self, locator):
        element = self.find_clickable(locator)
        self.scroll_to(element)
        self.driver.execute_script("arguments[0].click();", element)

    # клик по элементу полным циклом мыши: для компонентов,
    # слушающих mousedown и игнорирующих синтетический click
    def action_click(self, element):
        ActionChains(self.driver).move_to_element(element).click().perform()

    def get_text(self, locator):
        return self.find_visible(locator).text

    def fill(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    def loc(self, locator, *args):
        if args:
            by, value = locator
            return (by, value.format(*args))
        return locator

    def wait_url_contains(self, part):
        # дождаться появления в адресе страницы подстроки part
        WebDriverWait(self.driver, TIMEOUT).until(
            lambda d: part in d.current_url,
            message=f"Не дождались перехода на страницу {part}",
        )

    # клик по элементу и дождаться перехода на url
    @allure.step("Клик по элементу и ожидание URL {url}")
    def click_and_wait_url(self, locator, url):
        self.click(locator)
        self.wait_url_contains(url)

    # клик по элементу, открывающему новую вкладку,
    # и переключение драйвера на эту вкладку
    @allure.step("Клик по элементу и переключение на новую вкладку")
    def click_and_switch_to_new_window(self, locator):
        old_handles = self.driver.window_handles
        self.click(locator)
        WebDriverWait(self.driver, TIMEOUT).until(
            lambda d: len(d.window_handles) > len(old_handles)
        )
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def current_url_contains(self, url):
        return url in self.driver.current_url

