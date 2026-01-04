import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage
from pages.channel_page import ChannelPage
from pages.profile_page import ProfilePage
from pages.sidenavbar_page import SidenavbarPage
from pages.people_page import PeoplePage
import requests
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


ads_id ="knmkewj"
close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"

def setup_browser():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # Hide that you're using automation
    chrome_options.add_argument("--disable-popup-blocking")  # Disable pop-ups
    chrome_options.add_argument("--disable-default-apps")
    open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
    
    
    # Start the browser session
    resp = requests.get(open_url).json()
    if resp["code"] != 0:
        print(resp["msg"])
        print("Please check ads_id")
        sys.exit()

    chrome_driver = resp["data"]["webdriver"]
    service = Service(executable_path=chrome_driver)
    
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    wait = WebDriverWait(driver, 20)  # Increase the timeout if necessary
    return driver

def save_data_to_json(data, filename="user_data.json"):
    
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data successfully saved to {filename}")

def main():
    driver = setup_browser()
    profiles= []
    try:
        # login_page = LoginPage(driver)
        # login_page.login("sathishstoaschool153@gmail.com", "Rslack@333")
        # time.sleep(15)
        driver.get("https://app.slack.com/client/T013K620LTW/people/")

        # channel_page = ChannelPage(driver)
        # channel_page.navigate_to_channel("general")

        # sidenavbar_page = SidenavbarPage(driver)
        # sidenavbar_page.navigate_to_people()

        people_page = PeoplePage(driver)
        people_page.clear_default_filter()
        print("successfully cleared filter")
       
        profiles = people_page.get_all_user_profiles()

        for profile in profiles:
            print(f"Name: {profile['name']}, Email: {profile['email']}")

        save_data_to_json(profiles)
    except:
        for profile in profiles:
            print(f"Name: {profile['name']}, Email: {profile['email']}")

        save_data_to_json(profiles)
    finally:
        driver.quit()
        requests.get(close_url)

if __name__ == "__main__":
    main()
