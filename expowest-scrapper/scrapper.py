import json
import requests
import sys
import time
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
        sys.exit()

    chrome_driver = resp["data"]["webdriver"]  
    selenium_debug_address = f"127.0.0.1:{resp['data']['debug_port']}"  

    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", selenium_debug_address)

    try:
        service = Service(executable_path=chrome_driver)
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    except Exception as e:
        print(f"WebDriver error: {e}")
        sys.exit()

def wait_for_element(driver, selector, timeout=15):
    """Waits for an element to be present and returns it, else returns None."""
    try:
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, selector))
        )
    except:
        return None

def switch_to_iframe_if_needed(driver):
    """Switches to iframe if the scroll container is inside one."""
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for iframe in iframes:
        driver.switch_to.frame(iframe)
        print("Switched to an iframe, checking for scroll container...")
        if wait_for_element(driver, ".infinite-scroll-component", timeout=5):
            print("Found scroll container inside an iframe.")
            return True
        driver.switch_to.default_content()  # Switch back if not found
    return False

# def scroll_and_extract_links(driver):
#     """Scroll through infinite scroll container and extract all links."""
#     print("Waiting for the list to load...")

#     # Try switching to an iframe if necessary
#     switch_to_iframe_if_needed(driver)

#     scroll_container = wait_for_element(driver, ".infinite-scroll-component", timeout=20)

#     if not scroll_container:
#         print("ERROR: Could not locate the scroll container after multiple retries.")
#         return []

#     print("Found scroll container, beginning scroll and extraction...")

#     links_set = set()
#     previous_height = 0

#     while True:
#         driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll_container)

#         time.sleep(2)

#         links = driver.find_elements(By.CSS_SELECTOR, ".infinite-scroll-component a")
#         for link in links:
#             text = link.text.strip()
#             href = link.get_attribute("href")
#             if href:
#                 links_set.add((text, href))

#         new_height = driver.execute_script("return arguments[0].scrollHeight;", scroll_container)
#         if new_height == previous_height:
#             break
#         previous_height = new_height

#     print(f"Extracted {len(links_set)} links.")
#     return list(links_set)

def scroll_and_extract_links(driver):
    """Scroll through infinite scroll container and extract all links until no new ones appear."""
    print("Waiting for the list to load...")

    # Try switching to an iframe if necessary
    switch_to_iframe_if_needed(driver)

    scroll_container = wait_for_element(driver, ".infinite-scroll-component", timeout=20)

    if not scroll_container:
        print("ERROR: Could not locate the scroll container after multiple retries.")
        return []

    print("Found scroll container, beginning infinite scroll and extraction...")

    links_set = set()
    previous_links_count = 0
    max_scroll_attempts = 15  # Limit max scroll attempts to avoid infinite loops
    scroll_attempts = 0

    while scroll_attempts < max_scroll_attempts:
        print(scroll_attempts)
        # Extract all links currently visible
        links = driver.find_elements(By.CSS_SELECTOR, ".infinite-scroll-component a")
        for link in links:
            text = link.text.strip()
            href = link.get_attribute("href")
            if href:
                links_set.add((text, href))

        # Scroll down


        # PAUSE for manual selection
        input("Manually scrolling")
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll_container)
        time.sleep(12)  # Wait for new elements to load

        # Check if new data has been loaded
        if len(links_set) == previous_links_count:
            print("No new links loaded, stopping scroll.")
            break  # Stop if no new links appear
        else:
            print(f"Scrolled down... Collected {len(links_set)} links so far.")

        previous_links_count = len(links_set)
        scroll_attempts += 1

    print(f"Final count: Extracted {len(links_set)} links.")
    return list(links_set)


def save_data_to_json(data, filename="hall_a_links.json"):
    """Save extracted data to a JSON file."""
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data successfully saved to {filename}")

def main():
    driver = setup_browser()
    extracted_data = {}

    try:
        url = "https://www.expowest.com/en/exhibitor-list/2025-Exhibitor-List.html"
        print(f"Opening URL: {url}")
        driver.get(url)

        time.sleep(5)  

        # PAUSE for manual selection
        input("Manually select 'Fresh Ideas Tent' in the dropdown and press Enter to continue...")

        print("Waiting for the page to update after selection...")
        time.sleep(5)  # Ensure results load before scraping

        # Proceed to scrape after manual selection
        extracted_links = scroll_and_extract_links(driver)
        extracted_data["Fresh Ideas Tent"] = extracted_links

        save_data_to_json(extracted_data)

    except Exception as e:
        print(f"Error: {e}")
        save_data_to_json(extracted_data)
    finally:
        print("´")
        # driver.quit()
        # requests.get(close_url)

if __name__ == "__main__":
    main()
