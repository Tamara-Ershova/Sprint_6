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

        main_page.switch_to_new_window()

        assert OrderPage.DZEN_URL in main_page.get_current_url()

    def test_yandex_scooter_redirect(self,driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(MainPage.ORDER_BUTTON_HEADER)

        order_page = OrderPage(driver)
        order_page.click_scooter_logo()
        assert main_page.get_current_url() == MainPage.URL



