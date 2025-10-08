from selenium.webdriver.common.by import By


class MainPageLocators:

    SECTION_QUESTIONS = (By.XPATH, ".//div[@class='Home_FAQ__3uVm4']")
    HEADER_ORDER_BTN = (By.XPATH, ".//button[@class='Button_Button__ra12g']")
    MIDLE_ORDER_BTN = (
        By.XPATH,
        ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM']",
    )

    @staticmethod
    def get_question(n: int):
        return (By.XPATH, f".//div[@id='accordion__heading-{n}']")

    @staticmethod
    def get_text_accordion(n: int):
        return (By.XPATH, f".//div[@id='accordion__panel-{n}']")
