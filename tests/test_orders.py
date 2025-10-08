import allure
import pytest
from pages.order_page import OrderPage
from data.data import BASE_URL


class TestOrder:
    @pytest.mark.parametrize(
        "name, lastname, address, metro, phone, date, period, color, comment, button_position",
        [
            (
                "Иван",
                "Петров",
                "ул. Ленина, 10",
                "Арбатская",
                "89991234567",
                3,
                "сутки",
                "black",
                "Позвоните за 10 мин",
                "head",
            ),
            (
                "Ольга",
                "Сидорова",
                "ул. Мира, 25",
                "Сокольники",
                "89997654321",
                1,
                "двое суток",
                "grey",
                "Буду ждать",
                "bottom",
            ),
        ],
    )
    @allure.feature("Оформление заказа")
    @allure.story("Заказ с валидными данными")
    @allure.title("Заказ самоката для {name} {lastname}")
    def test_create_order_success(
        self,
        driver,
        name,
        lastname,
        address,
        metro,
        phone,
        date,
        period,
        color,
        comment,
        button_position,
    ):
        page = OrderPage(driver)
        driver.get(BASE_URL)

        page.click_on_order_button(button_position)

        page.fill_personal_info(name, lastname, address, metro, phone)
        order_date = page.get_date_plus_days(date)
        page.fill_rent_info(order_date, period, color, comment)

        page.confirm_order()
        with allure.step("Проверка успешности заказа"):
            assert page.check_order_success()
