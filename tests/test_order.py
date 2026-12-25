import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA_1, ORDER_DATA_2


class TestOrder:
    @pytest.mark.parametrize('order_button_locator, user_data', [
        (MainPage.ORDER_BUTTON_HEADER, ORDER_DATA_1),
        (MainPage.ORDER_BUTTON_BOTTOM, ORDER_DATA_2),

    ])

    def test_order_check(self, driver, order_button_locator, user_data):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(order_button_locator)

        order_page = OrderPage(driver)
        order_page.fill_first_step(user_data)
        order_page.fill_second_step(user_data)
        order_page.click_yes_button()
        
        assert order_page.is_order_success_modal_displayed()







    
