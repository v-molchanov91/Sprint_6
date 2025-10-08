from selenium.webdriver.common.by import By


class OrderPageLocators:
    INPUT_NAME = (By.XPATH, ".//input[@placeholder='* Имя']")
    INPUT_LAST_NAME = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_PHONE = (
        By.XPATH,
        ".//input[@placeholder='* Телефон: на него позвонит курьер']",
    )
    INPUT_UNDERGROUND = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    UNDERGROUND_OPTION = (By.XPATH, "//div[@class='select-search__select']//li")
    FURTHER_BUTTON = (By.XPATH, ".//button[text()='Далее']")
    TITLE_OBOUT_RENT = (By.XPATH, ".//div[text()='Про аренду']")
    INPUT_DATE = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    DATE_OPTION = (
        By.XPATH,
        ".//div[@class='react-datepicker__week']//div[@tabindex='0']",
    )
    INPUT_TIME_RENT = (By.CLASS_NAME, "Dropdown-arrow")
    INPUT_COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    BUTTON_ORDER = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']",
    )
    ORDER_MODAL = (By.XPATH, ".//div[text()='Хотите оформить заказ?']")
    OK_BUTTON = (By.XPATH, ".//button[text()='Да']")
    SCOOTER_BUTTON = (By.XPATH, ".//img[@alt='Scooter']")
    YANDEX_BUTTON = (By.XPATH, ".//img[@alt='Yandex']")
    SUCCESS_ORDER = (By.XPATH, ".//div[text()='Заказ оформлен']")

    @staticmethod
    def color_input(color):
        return (By.XPATH, f".//input[@id='{color}']")
