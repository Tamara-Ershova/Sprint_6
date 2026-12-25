import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.main_page import MainPage
from pages.order_page import OrderPage

class TestLogoRedirect:

    def test_yandex_logo_redirect(self,driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(MainPage.ORDER_BUTTON_HEADER)

        order_page = OrderPage(driver)
        order_page.click_yandex_logo()

        WebDriverWait(driver,10).until(expected_conditions.number_of_windows_to_be(2))
        driver.switch_to.window(driver.window_handles[1])        
        WebDriverWait(driver,10).until(lambda d: d.current_url!="about:blank")


        assert OrderPage.DZEN_URL in driver.current_url

    def test_yandex_scooter_redirect(self,driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(MainPage.ORDER_BUTTON_HEADER)

        order_page = OrderPage(driver)
        order_page.click_scooter_logo()
        assert driver.current_url == MainPage.URL



