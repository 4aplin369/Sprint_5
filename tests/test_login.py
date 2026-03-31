import src.data as data

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import Locators as l


class TestLogin:
    def test_login_correct_user(self, chrome):

        chrome.find_element(*l.login_button).click()

        chrome.find_element(*l.email_login_input).send_keys(data.CORRECT_EMAIL)
        chrome.find_element(*l.pass_login_input).send_keys(data.CORRECT_PASS)
        chrome.find_element(*l.submit_button_login).click()

        WebDriverWait(chrome, 30).until(
            expected_conditions.visibility_of_element_located(l.user_avatar)
        )

        avatar = chrome.find_element(*l.user_avatar)
        user_text = chrome.find_element(*l.user_name)

        assert (
            chrome.current_url == data.LOGIN_URL
            and avatar.is_displayed()
            and user_text.text == "User."
        )
