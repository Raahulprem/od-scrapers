import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains

from pages.profile_page import ProfilePage

from utilities.save_data import save_data_to_json


class PeoplePage(BasePage):
    FILTER_BUTTON = (By.XPATH, "//*[contains(text(), 'Filters ')]")
    CLEARFILTER_BUTTON = (By.XPATH, "//*[contains(text(), 'Clear filters')]")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(text(), 'Search')]")
    USER_ITEM_SELECTOR = (By.CSS_SELECTOR, "div.p-browse_page_member_card_entity" )
    NEXT_BUTTON = (By.CSS_SELECTOR, "button[data-qa='c-pagination_forward_btn']")
    PREV_BUTTON = (By.CSS_SELECTOR, "button[data-qa='c-pagination_back_btn']")

    def clear_default_filter(self):
        self.click(self.FILTER_BUTTON)
        self.click(self.CLEARFILTER_BUTTON)
        self.click(self.SEARCH_BUTTON)

    def is_next_button_disabled(self):
        try:
            next_button = self.wait_for_element(self.NEXT_BUTTON)

            # check if the button has a disabled class (e.g., 'disabled' or 'button--disabled')
            disabled_class = "c-button--disabled"  # Replace this with the correct disabled class if needed
            if disabled_class in next_button.get_attribute("class"):
                return True

            # If no disabling attribute is found, assume the button is active
            return False
        except Exception as e:
            print(f"Failed to check next button state: {e}")
            return True  # Assume it's disabled if an exception occurs

    def click_next_button(self):
        if not self.is_next_button_disabled():
            next_button = self.wait_for_element(self.NEXT_BUTTON)
            next_button.click()
            print("Clicked the Next button")
        else:
            print("Next button is disabled, cannot paginate further.")




    def get_all_user_items(self):
        time.sleep(5)
        user_list_items = self.wait_for_all_elements(self.USER_ITEM_SELECTOR)
        return user_list_items
    
    def get_all_user_profiles(self):
        all_user_profiles = []
        page_count = 1

        while True:
            print(f"Processing page {page_count}")
            user_list_items = self.get_all_user_items()  # Fetch users on the current page
            user_profiles_per_page = self.get_user_current_page(user_list_items, page_count)

            if user_profiles_per_page:
                all_user_profiles += user_profiles_per_page

            # Check if there are more pages to load
            if self.is_next_button_disabled():
                print("Next button is disabled, stopping the page navigation!")

                break  # Stop paginating if next button is disabled

            self.click_next_button()
            time.sleep(5)

            page_count += 1

    def get_user_current_page(self, user_list_items, page):
        print("inside get all user details")
        user_details_current_page = []

        user_count = 0
        for user in user_list_items:
            if user_count == 5:
                break

            time.sleep(5)
            user.click()  # Click to open the user profile
            

            # Fetch details using the ProfilePage's get_user_details method
            profile_page = ProfilePage(self.driver)
            user_details = profile_page.get_profile_details(page)
            if user_details:
                user_details_current_page.append(user_details)
            print(user_details_current_page)
            user_count += 1
            print("--- user details list length : ", len(user_details_current_page))
            print(" --- user count per page: ", user_count)

            
        return user_details_current_page
                
    

        
