import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests

# AdsPower Setup
ads_id = "knwioga"
close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"

def setup_browser():
    # Start AdsPower session
    open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
    resp = requests.get(open_url).json()
    if resp["code"] != 0:
        print(resp["msg"])
        print("Please check ads_id")
        exit()

    chrome_driver = resp["data"]["webdriver"]
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    service = Service(chrome_driver)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def scrape_page(driver):
    data = []
    try:
        # Locate the parent element containing the app list
        parent_list = driver.find_element(By.XPATH, '//*[@id="charts-content-section"]/ol')
        app_elements = parent_list.find_elements(By.TAG_NAME, "li")
        
        for app in app_elements:
            try:
                # Scrape app details
                name = app.find_element(By.CSS_SELECTOR, ".we-clamp--visual").text.strip()
                developer = app.find_element(By.CSS_SELECTOR, ".we-lockup__subtitle").text.strip()
                url = app.find_element(By.TAG_NAME, "a").get_attribute("href")
                
                # Add data to the list
                data.append({
                    "name": name,
                    "developer": developer,
                    "url": url
                })
            except Exception as e:
                print(f"Error processing app element: {e}")
    except Exception as e:
        print(f"Error locating app list: {e}")
    return data

def scroll_to_bottom(driver):
    try:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)  # Allow time for new content to load
    except Exception as e:
        print(f"Error scrolling: {e}")

def save_data_to_json(data, filename="scraped_apps.json"):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Data saved to {filename}")

def main(url):
    driver = setup_browser()
    all_data = []

    try:
        driver.get("https://apps.apple.com/gb/charts/iphone/top-paid-apps/36")
        
        # Scrape all apps until no more content is loaded
        prev_length = 0
        while True:
            # Scrape the current page
            page_data = scrape_page(driver)
            all_data.extend(page_data)
            all_data = list({v['url']: v for v in all_data}.values())  # Remove duplicates
            
            # Scroll to load more apps
            scroll_to_bottom(driver)
            
            # Check if new content was loaded
            if len(all_data) == prev_length:
                break
            prev_length = len(all_data)
        
        # Save to JSON
        save_data_to_json(all_data)
    finally:
        driver.quit()
        requests.get(close_url)  # Close AdsPower session

if __name__ == "__main__":
    urls = ["https://apps.apple.com/gb/charts/ipad/books-apps/6018?chart=top-paid", "https://apps.apple.com/gb/charts/ipad/books-apps/6018?chart=top-paid"]
    main()
