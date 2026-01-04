import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SidenavbarPage(BasePage):
    MORE_MENU_BUTTON = (By.ID, "browse")
    PEOPLE_BUTTON = (By.ID, "people-description-title")

    def navigate_to_people(self):
        time.sleep(2)
        self.click(self.MORE_MENU_BUTTON)
        time.sleep(1)
        self.click(self.PEOPLE_BUTTON)
