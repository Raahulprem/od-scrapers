import json
import time
import requests
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Replace with your AdsPower user ID
ads_id = "knwioga"
open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"

def setup_browser():
    """Sets up a Selenium WebDriver using AdsPower."""
    print("Starting AdsPower browser session...")

    resp = requests.get(open_url).json()
    print("AdsPower Response:", resp)

    if resp.get("code") != 0:
        print("Error:", resp.get("msg"))
        return None  # Return None instead of exiting

    try:
        chrome_driver = resp["data"]["webdriver"]
        selenium_debug_address = f"127.0.0.1:{resp['data']['debug_port']}"

        chrome_options = Options()
        chrome_options.add_experimental_option("debuggerAddress", selenium_debug_address)

        service = Service(executable_path=chrome_driver)
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    except Exception as e:
        print(f"WebDriver error: {e}")
        return None  # Return None instead of exiting

def wait_for_element(driver, selector, timeout=15):
    """Waits for an element to be present and returns it, else returns None."""
    try:
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, selector))
        )
    except:
        return None

def scrape_data(driver, post_url):
    """Scrapes LinkedIn post reactors and comments."""
    extracted_data = {"post_url": post_url, "reactors": [], "commenters": []}

    try:
        print(f"Opening LinkedIn post: {post_url}")
        driver.get(post_url)
        time.sleep(5)

        # Extract people who reacted
        reactors = driver.find_elements(By.CSS_SELECTOR, 'a[data-test-reactions]')
        for reactor in reactors:
            try:
                name = reactor.find_element(By.CSS_SELECTOR, "span[dir='ltr']").text
                profile_url = reactor.find_element(By.CSS_SELECTOR, "a.app-aware-link").get_attribute("href")
                extracted_data["reactors"].append({"name": name, "profile_url": profile_url})
            except:
                continue

        # Extract people who commented
        comment_elements = driver.find_elements(By.CSS_SELECTOR, "article.comments-comment-item")
        for comment in comment_elements:
            try:
                name = comment.find_element(By.CSS_SELECTOR, "span.comments-post-meta__name").text
                profile_url = comment.find_element(By.CSS_SELECTOR, "a.app-aware-link").get_attribute("href")
                comment_text = comment.find_element(By.CSS_SELECTOR, "span.comments-comment-item__main-content").text
                extracted_data["commenters"].append({"name": name, "profile_url": profile_url, "comment": comment_text})
            except:
                continue

    except Exception as e:
        print(f"Error while scraping: {e}")

    return extracted_data

def save_data_to_json(data, filename="linkedin_post_data.json"):
    """Saves extracted data to a JSON file."""
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data successfully saved to {filename}")

def main():
    driver = setup_browser()  # Ensure driver is initialized before proceeding

    if driver is None:
        print("ERROR: Failed to initialize browser.")
        return  # Exit without running the script

    post_url = input("Enter LinkedIn post URL: ")
    extracted_data = scrape_data(driver, post_url)
    
    save_data_to_json(extracted_data)

    # if driver:
        # driver.quit()
        # requests.get(close_url)  # Stop AdsPower session

if __name__ == "__main__":
    main()
