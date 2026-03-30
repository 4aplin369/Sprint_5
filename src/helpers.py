import src.data as data


from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from datetime import datetime
from src.locators import Locators as l


class Helpers:
    def genetated_email():
        par_for_email = int(datetime.now().timestamp())
        email = f"test{par_for_email}@test.com"
        return email

    def open_reg_popup(chrome):
        chrome.find_element(*l.login_button).click()
        WebDriverWait(chrome, 5).until(
            expected_conditions.visibility_of_element_located(l.no_account_button)
        )

        chrome.find_element(*l.no_account_button).click()
        WebDriverWait(chrome, 5).until(
            expected_conditions.visibility_of_element_located(l.submit_reg_button)
        )

    def genetated_new_ad_name():
        new_ad_name = int(datetime.now().timestamp())
        return new_ad_name
    
    def login(chrome):
        chrome.find_element(*l.login_button).click()

        chrome.find_element(*l.email_login_input).send_keys(data.CORRECT_EMAIL)
        chrome.find_element(*l.pass_login_input).send_keys(data.CORRECT_PASS)
        chrome.find_element(*l.submit_button_login).click()
        WebDriverWait(chrome, 30).until(
            expected_conditions.visibility_of_element_located(l.user_avatar)
        )
