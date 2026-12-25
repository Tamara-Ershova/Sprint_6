from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class MainPage:

    URL = 'https://qa-scooter.education-services.ru/'

    #1Локаторы
    COOKIE_BUTTON = (By.ID,'rcc-confirm-button')
    FAQ_HEADING = (By.XPATH, "//div[contains(text(), 'Вопросы о важном')]")
    ORDER_BUTTON_HEADER = (By.XPATH, "//div[contains(@class,'Header_Nav')]//button[text() = 'Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class,'Home_RoadMap')]//button[text() = 'Заказать']")

    def __init__(self,driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def accept_cookies(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.COOKIE_BUTTON)).click()

    def scroll_to_faq(self):
        element = self.driver.find_element(*self.FAQ_HEADING)   
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",element)

    def click_faq_question(self,index):
        question_locator = (By.ID, f'accordion__heading-{index}')   
        element = WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(question_locator))
        self.driver.execute_script("arguments[0].click();", element)

    def get_faq_answer_text(self,index):
        answer_locator = (By.ID, f'accordion__panel-{index}')
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(answer_locator)).text

    def click_order_button(self,locator):
        order_button = WebDriverWait(self.driver,10).until(expected_conditions.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)
        self.driver.execute_script("arguments[0].click();", order_button)

