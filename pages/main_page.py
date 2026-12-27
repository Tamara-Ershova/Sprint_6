from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):

    URL = 'https://qa-scooter.education-services.ru/'

    COOKIE_BUTTON = (By.ID,'rcc-confirm-button')
    FAQ_HEADING = (By.XPATH, "//div[contains(text(), 'Вопросы о важном')]")
    ORDER_BUTTON_HEADER = (By.XPATH, "//div[contains(@class,'Header_Nav')]//button[text() = 'Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class,'Home_RoadMap')]//button[text() = 'Заказать']")

    def open(self):
        self.open_url(self.URL)

    def accept_cookies(self):
        self.click_element(self.COOKIE_BUTTON)

    def scroll_to_faq(self):
        self.scroll_to_element(self.FAQ_HEADING)

    def click_faq_question(self,index):
        question_locator = (By.ID, f'accordion__heading-{index}')   
        self.click_element_js(question_locator)

    def get_faq_answer_text(self,index):
        answer_locator = (By.ID, f'accordion__panel-{index}')
        return self.get_element_text(answer_locator)

    def click_order_button(self,locator):
        self.scroll_and_click_js(locator)

