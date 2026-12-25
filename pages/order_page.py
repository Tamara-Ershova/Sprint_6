from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class OrderPage:

    #1Локаторы:
    NAME_INPUT = (By.XPATH, "//input[@placeholder = '* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder = '* Фамилия']")
    ADRESS_INPUT = (By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']")
    SUBWAY_DROPDOWN = (By.XPATH, "//input[@placeholder = '* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder = '* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text() = 'Далее']")
    DATE_INPUT = (By.XPATH, "//input[@placeholder = '* Когда привезти самокат']")
    RENT_PERIOD_DROPDOWN = (By.XPATH, "//div[text() = '* Срок аренды']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder = 'Комментарий для курьера']")
    ORDER_BUTTON_SUBMIT = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text() = 'Заказать']")
    YES_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text() = 'Да']")
    ORDER_SUCCESS_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")

    DZEN_URL = "https://dzen.ru/"

    def __init__(self,driver):
        self.driver = driver

    def order_name(self, name):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.NAME_INPUT)).send_keys(name)    

    def order_surname(self, surname):
        self.driver.find_element(*self.SURNAME_INPUT).send_keys(surname)

    def order_adress(self, adress):
        self.driver.find_element(*self.ADRESS_INPUT).send_keys(adress)

    #метод выбора метро
    def select_subway_station(self, metro):   
        input_field = WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.SUBWAY_DROPDOWN))
        input_field.click()
        input_field.send_keys(metro)

        station_locator = (By.XPATH, f"//div[@class='select-search__select']//button[.//div[text() = '{metro}']]")
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(station_locator)).click()
        

    def order_phone(self, phone):
            self.driver.find_element(*self.PHONE_INPUT).send_keys(phone)  

    def click_next_button(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.NEXT_BUTTON)).click()

    
    def fill_first_step(self, data):
        self.order_name(data["name"])
        self.order_surname(data["surname"])
        self.order_adress(data["address"])
        self.select_subway_station(data["metro"])
        self.order_phone(data["phone"])
        self.click_next_button()

    def order_date(self, date):
        date_input = WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.DATE_INPUT))
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    #метод  выбора срока аренды
    def select_rent_period(self,period):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.RENT_PERIOD_DROPDOWN)).click()
        option_locator = (By.XPATH, f"//div[@class='Dropdown-option' and text() = '{period}']")
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(option_locator)).click()        

    #метод выбора цвета
    def select_color(self,color):
        locator = (By.ID,color)
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(locator)).click()

    def order_comment(self, comment):
        self.driver.find_element(*self.COMMENT_INPUT).send_keys(comment)  

    def click_order_button_submit(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.ORDER_BUTTON_SUBMIT)).click()

    def fill_second_step (self, data):
        self.order_date(data["date"])
        self.select_rent_period(data["period"])
        self.select_color(data["color"])
        self.order_comment(data["comment"])
        self.click_order_button_submit()        

    def click_yes_button(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.YES_BUTTON)).click()  

    #отображение модального окна об успешном заказе
    def is_order_success_modal_displayed(self):
        element = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.ORDER_SUCCESS_HEADER))
        return element.is_displayed()

    def click_yandex_logo(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.YANDEX_LOGO)).click()  

    def click_scooter_logo(self):
        WebDriverWait(self.driver,10).until(expected_conditions.element_to_be_clickable(self.SCOOTER_LOGO)).click()  
        
    

   