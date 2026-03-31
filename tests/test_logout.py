from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import Locators as l
from src.helpers import Helpers as h


class TestLogout:
    def test_logout_correct_user(self, chrome):

        h.login(chrome)

        chrome.find_element(*l.exit_button).click()

        assert (
            WebDriverWait(chrome, 5).until(
                expected_conditions.invisibility_of_element_located(l.user_avatar)
            )
            and WebDriverWait(chrome, 5).until(
                expected_conditions.invisibility_of_element_located(l.user_name)
            )
            and WebDriverWait(chrome, 5).until(
                expected_conditions.visibility_of_element_located(l.login_button)
            )
        )
