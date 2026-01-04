# channel_page.py

import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ChannelPage(BasePage):
    def navigate_to_channel(self, channel_name):
        channel_xpath = f"//span[@class='p-channel_sidebar__name']//span[text()='{channel_name}']"
        time.sleep(10)
        self.click((By.XPATH, channel_xpath))
