import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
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
        parent_div = driver.find_element(By.CLASS_NAME, "flex.flex-col.divide-y.divide-gray-200")
        print(parent_div, "parent_div")
        child_elements = parent_div.find_elements(By.XPATH, "./*")  # Locate all children
        print(child_elements, "child_elements")
        for child in child_elements:
            try:
                # Adjust the selectors as per actual HTML structure
                name = child.find_element(By.TAG_NAME, "h3").text.strip()  # Example: Name in <h3>
                company = child.find_element(By.TAG_NAME, "p").text.strip()  # Example: Name in <h3>
                email_href = child.find_element(By.XPATH, ".//a[contains(@href, 'mailto:')]").get_attribute("href").strip()
                email = email_href.replace("mailto:", "").strip() 
                print({"name": name, "email": email, "company": company})
                data.append({"name": name, "email": email, "company": company})
            except Exception as e:
                print(f"Error processing element: {e}")
    except Exception as e:
        print(f"Error locating parent div: {e}")
    return data

def go_to_next_page(driver):
    try:
        next_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@wire:click, 'nextPage')]"))
        )
        next_button.click()
        time.sleep(3)  # Wait for the page to load
        return True
    except Exception as e:
        print("No more pages or error navigating to the next page:", e)
        return False

def save_data_to_json(data, filename="scraped_data2.json"):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Data saved to {filename}")

def main():
    driver = setup_browser()
    count = 1
    all_data = []

    try:
        driver.get("https://www.taxbuzz.com/pros")  # Replace with the target URL

        # Scrape all pages
        while True:
            page_data = scrape_page(driver)
            all_data.extend(page_data)
            count = count + 1
            driver.get(f"https://www.taxbuzz.com/pros?page={count}")
            if count > 1874:
                break
            # if not go_to_next_page(driver):
            #     break

        # Save to JSON
        save_data_to_json(all_data)
    finally:
        driver.quit()
        requests.get(close_url)  # Close AdsPower session

if __name__ == "__main__":
    main()
