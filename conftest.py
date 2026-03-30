import pytest
import src.data as data

from selenium import webdriver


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

