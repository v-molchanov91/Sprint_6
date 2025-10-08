from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.order_form_page_locators import OrderPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from datetime import datetime, timedelta
from allure import step


class OrderPage(BasePage):

    @step("Кликнуть по кнопке 'Заказать' ({position})")
    def click_on_order_button(self, position="head"):
        if position == "head":
            order_header_btn = self.wait.until(
                EC.element_to_be_clickable(MainPageLocators.HEADER_ORDER_BTN)
            )
            order_header_btn.click()
        else:
            order_midle_btn = self.wait.until(
                EC.element_to_be_clickable(MainPageLocators.MIDLE_ORDER_BTN)
            )
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", order_midle_btn
            )
            order_midle_btn.click()

    @step(
        "Заполнить личные данные ({first_name}, {last_name}, {address}, метро {underground}, {phone_number})"
    )
    def fill_personal_info(
        self, first_name, last_name, address, underground, phone_number
    ):
        self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.INPUT_NAME)
        ).send_keys(first_name)
        self.driver.find_element(*OrderPageLocators.INPUT_LAST_NAME).send_keys(
            last_name
        )
        self.driver.find_element(*OrderPageLocators.INPUT_ADDRESS).send_keys(address)
        self.driver.find_element(*OrderPageLocators.INPUT_UNDERGROUND).send_keys(
            underground
        )
        self.driver.find_element(*OrderPageLocators.UNDERGROUND_OPTION).click()
        self.driver.find_element(*OrderPageLocators.INPUT_PHONE).send_keys(phone_number)
        self.driver.find_element(*OrderPageLocators.FURTHER_BUTTON).click()

    @step("Заполнить данные аренды: дата={date}, срок={period}, цвет={color}")
    def fill_rent_info(self, date, period, color, comment):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.TITLE_OBOUT_RENT))
        self.driver.find_element(*OrderPageLocators.INPUT_DATE).send_keys(date)
        self.driver.find_element(*OrderPageLocators.DATE_OPTION).click()
        rent_input = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.INPUT_TIME_RENT)
        )
        rent_input.click()
        self.driver.find_element(By.XPATH, f".//div[text()='{period}']").click()
        self.driver.find_element(*OrderPageLocators.color_input(color)).click()
        self.driver.find_element(*OrderPageLocators.INPUT_COMMENT).send_keys(comment)
        self.driver.find_element(*OrderPageLocators.BUTTON_ORDER).click()

    @step("Подтвердить заказ")
    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_MODAL))
        self.driver.find_element(*OrderPageLocators.OK_BUTTON).click()

    @step("Проверить успешность заказа")
    def check_order_success(self):
        return self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_ORDER)
        ).is_displayed()

    @step("Перейти на главную страницу 'Самокат'")
    def go_to_home_via_logo(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SCOOTER_BUTTON)
        ).click()

    @step("Перейти на главную страницу 'Dzen'")
    def go_to_yandex(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.YANDEX_BUTTON)
        ).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def get_date_plus_days(self, days: int = 1):
        target_date = datetime.now() + timedelta(days=days)
        return target_date.strftime("%d.%m.%Y")
