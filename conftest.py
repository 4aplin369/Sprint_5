import pytest
import src.data as data

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import Locators as l


def browser_settings():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--no-sandbox")
    width, height = data.RESOLUTION
    chrome_options.add_argument(f"--window-size={width},{height}")
    return chrome_options


@pytest.fixture
def chrome():
    chrome = webdriver.Chrome(options=browser_settings())
    chrome.get(data.DEFAULT_URL)
    yield chrome
    chrome.quit()


@pytest.fixture
def login(chrome):
    chrome.find_element(*l.login_button).click()

    chrome.find_element(*l.email_login_input).send_keys(data.CORRECT_EMAIL)
    chrome.find_element(*l.pass_login_input).send_keys(data.CORRECT_PASS)
    chrome.find_element(*l.submit_button_login).click()
    WebDriverWait(chrome, 30).until(
        expected_conditions.visibility_of_element_located(l.user_avatar)
    )
    return login
