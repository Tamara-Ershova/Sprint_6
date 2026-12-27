from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderPage(BasePage):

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


    def order_name(self, name):
        self.fill_input(self.NAME_INPUT, name)  

    def order_surname(self, surname):
        self.fill_input(self.SURNAME_INPUT, surname)  

    def order_adress(self, adress):
        self.fill_input(self.ADRESS_INPUT, adress)  

    def select_subway_station(self, metro):   
        self.click_element(self.SUBWAY_DROPDOWN)
        self.fill_input(self.SUBWAY_DROPDOWN, metro)

        station_locator = (By.XPATH, f"//div[@class='select-search__select']//button[.//div[text() = '{metro}']]")
        self.click_element(station_locator)
        

    def order_phone(self, phone):
        self.fill_input(self.PHONE_INPUT, phone)    

    def click_next_button(self):
        self.click_element(self.NEXT_BUTTON)

    
    def fill_first_step(self, data):
        self.order_name(data["name"])
        self.order_surname(data["surname"])
        self.order_adress(data["address"])
        self.select_subway_station(data["metro"])
        self.order_phone(data["phone"])
        self.click_next_button()

    def order_date(self, date):
        self.fill_input_and_submit(self.DATE_INPUT,date)

    def select_rent_period(self,period):
        self.click_element(self.RENT_PERIOD_DROPDOWN)
        option_locator = (By.XPATH, f"//div[@class='Dropdown-option' and text() = '{period}']")
        self.click_element(option_locator)       

    def select_color(self,color):
        locator = (By.ID,color)
        self.click_element(locator)

    def order_comment(self, comment):
        self.fill_input(self.COMMENT_INPUT, comment)   

    def click_order_button_submit(self):
        self.click_element(self.ORDER_BUTTON_SUBMIT)

    def fill_second_step (self, data):
        self.order_date(data["date"])
        self.select_rent_period(data["period"])
        self.select_color(data["color"])
        self.order_comment(data["comment"])
        self.click_order_button_submit()        

    def click_yes_button(self):
        self.click_element(self.YES_BUTTON)

    def is_order_success_modal_displayed(self):
        return self.is_element_displayed(self.ORDER_SUCCESS_HEADER)

    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)

    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)
        
    

   