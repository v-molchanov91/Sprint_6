from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from allure import step


class MainPage(BasePage):

    @step("Прокрутить до раздела 'Вопросы о важном'")
    def scroll_to_question(self):
        self.scroll_to_element(MainPageLocators.SECTION_QUESTIONS)

    @step("Кликнуть на вопрос #{index}")
    def click_question(self, index):
        question = self.wait.until(
            EC.element_to_be_clickable((MainPageLocators.get_question(index)))
        )
        question.click()

    @step("Получить текст ответа на вопрос #{index}")
    def get_answer_text(self, index):
        return self.wait.until(
            EC.visibility_of_element_located(
                (MainPageLocators.get_text_accordion(index))
            )
        ).text
