# contains common functionality across pages


# base_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def wait_for_element(self, by_locator):
        return self.wait.until(EC.presence_of_element_located(by_locator))
    
    def wait_for_all_elements(self, by_locator):
        return self.wait.until(EC.presence_of_all_elements_located(by_locator))

    def click(self, by_locator):
        element = self.wait_for_element(by_locator)
        element.click()

    def get_text(self, by_locator):
        element = self.wait_for_element(by_locator)
        return element.text
    
    def get_href(self, by_locator):
        element = self.wait_for_element(by_locator)
        return element.get_attribute("href")

    def send_keys(self, by_locator, text):
        element = self.wait_for_element(by_locator)
        element.send_keys(text)
