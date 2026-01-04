# profile_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
from pages.base_page import BasePage

class ProfilePage(BasePage):
    AVATAR_STACK = (By.XPATH, "//div[@class='p-avatar_stack__stack__avatars']")
    CLOSE_BUTTON = (By.CSS_SELECTOR, "button[data-qa='close_flexpane']")
    EMAIL_SELECTOR = (By.CSS_SELECTOR, "div.p-rimeto_member_profile_field__value a")
    LINK_SELECTOR = (By.CSS_SELECTOR, "div.p-rimeto_profile_sections__element--edit a")
    USER_NAME_SELECTOR = (By.CSS_SELECTOR, 'span.c-member_name')
    USER_LIST_ITEM_SELECTOR = (By.CSS_SELECTOR, "div.p-ia_details_popover__members_list_item_member")

    def open_user_list(self):
        self.click(self.AVATAR_STACK)
        time.sleep(2)

    def get_profile_details(self, page):
        print(" --- inside profile details function -----")
        time.sleep(4)
        try:
            user_name = self.wait_for_element((By.CSS_SELECTOR, 'div span.p-r_member_profile__name__text')).text.strip()
        except Exception as e:
            print(e)
            user_name = None
        print(user_name)

        
        print(f"Fetching profile for user: ")
        email = ""
        linkedin_twitter = ""
        try:
            try:
                email = self.get_text(self.EMAIL_SELECTOR)
            except:
                email = None
                
            try:
                linkedin_twitter = self.get_href(self.LINK_SELECTOR)
            except:
                linkedin_twitter = ""
            
            user_details = {
                'name': user_name,
                'email': email,
                'linkedin_twitter': linkedin_twitter,
                'page': page
            }
            
            return user_details
        
        except Exception as e:
            print(f"Failed to get profile info for {user_name}: {e}")
        finally:
           print("success fully fetched the details for:", user_name)


  