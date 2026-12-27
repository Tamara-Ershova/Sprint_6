from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.keys import Keys

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        element.click()

    def fill_input(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator)).text

    def switch_to_new_window(self, window_count=2):
        self.wait.until(expected_conditions.number_of_windows_to_be(window_count))
        self.driver.switch_to.window(self.driver.window_handles[-1])        
        self.wait.until(lambda d: d.current_url!="about:blank")

    def find_clickable_element(self, locator):
        return self.wait.until(expected_conditions.element_to_be_clickable(locator))

    def scroll_to_element(self,locator):
        element = self.wait.until(expected_conditions.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",element)

    def click_element_js(self,locator):
        element = self.find_clickable_element(locator)
        self.driver.execute_script("arguments[0].click();",element)

    def scroll_and_click_js(self,locator):
        element = self.wait.until(expected_conditions.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

    def is_element_displayed(self,locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator)).is_displayed

    def fill_input_and_submit(self, locator, value):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        element.send_keys(value)
        element.send_keys(Keys.ENTER)

    def get_current_url(self):
        return self.driver.current_url    

            


