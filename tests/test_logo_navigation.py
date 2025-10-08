import allure
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from pages.order_page import OrderPage
from data.data import BASE_URL


@allure.feature("Навигация")
class TestLogoNavigation:

    @allure.story("Переход на главную страницу 'Самокат'")
    def test_go_to_home_via_scooter_logo(self, driver):
        page = OrderPage(driver)
        driver.get(BASE_URL)

        page.click_on_order_button()
        page.go_to_home_via_logo()

        current_url = driver.current_url
        with allure.step("Проверка перехода на главную страницу 'Самокат'"):
            assert (
                current_url == BASE_URL + "/"
            ), f"Ожидался переход на {BASE_URL}, но открылась {current_url}"

    @allure.story("Переход на главную страницу 'Dzen'")
    def test_go_to_yandex_dzen(self, driver):
        page = OrderPage(driver)
        driver.get(BASE_URL)
        page.click_on_order_button()

        page.go_to_yandex()

        WebDriverWait(driver, 15).until(lambda d: d.current_url != "about:blank")

        new_url = driver.current_url
        with allure.step("Проверка перехода на главную страницу 'Dzen'"):
            assert (
                "dzen.ru" in new_url
            ), f"Ожидался переход на dzen.ru, но открыт {new_url}"
