import src.data as data

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import Locators as l
from src.helpers import TestHelpers as h


class TestRegistration:
    def test_registration_new_user(self, chrome):

        h.open_reg_popup(chrome)
        chrome.find_element(*l.email_reg_input).send_keys(h.genetated_email())
        chrome.find_element(*l.pass_reg_input).send_keys(data.CORRECT_PASS)
        chrome.find_element(*l.pass_reg_repeat_input).send_keys(data.CORRECT_PASS)

        chrome.find_element(*l.submit_reg_button).click()

        WebDriverWait(chrome, 30).until(
            expected_conditions.visibility_of_element_located(l.user_avatar)
        )

        avatar = chrome.find_element(*l.user_avatar)
        user_text = chrome.find_element(*l.user_name)

        assert (
            chrome.current_url == data.REG_URL
            and avatar.is_displayed()
            and user_text.text == "User."
        )

    def test_registration_incorrect_email(self, chrome):

        h.open_reg_popup(chrome)

        chrome.find_element(*l.email_reg_input).send_keys("testemail.test")
        chrome.find_element(*l.pass_reg_input).send_keys(data.CORRECT_PASS)
        chrome.find_element(*l.pass_reg_repeat_input).send_keys(data.CORRECT_PASS)

        chrome.find_element(*l.submit_reg_button).click()

        WebDriverWait(chrome, 30).until(
            expected_conditions.visibility_of_element_located(l.error_message)
        )

        error_message = chrome.find_element(*l.error_message)
        reg_form = chrome.find_element(*l.reg_popup)
        email_input_border = reg_form.find_element(*l.email_input_border)
        pass_input_border = reg_form.find_element(*l.pass_input_border)
        pass_repeat_input_border = reg_form.find_element(*l.pass_repeat_input_border)
        red_border = "rgba(255, 105, 114, 1)"

        assert (
            error_message.text == "Ошибка"
            and email_input_border.value_of_css_property("border-bottom-color")
            == red_border
            and pass_input_border.value_of_css_property("border-bottom-color")
            == red_border
            and pass_repeat_input_border.value_of_css_property("border-bottom-color")
            == red_border
        )

    def test_registration_email_already_exist(self, chrome):

        h.open_reg_popup(chrome)

        chrome.find_element(*l.email_reg_input).send_keys(data.CORRECT_EMAIL)
        chrome.find_element(*l.pass_reg_input).send_keys(data.CORRECT_PASS)
        chrome.find_element(*l.pass_reg_repeat_input).send_keys(data.CORRECT_PASS)

        chrome.find_element(*l.submit_reg_button).click()

        WebDriverWait(chrome, 30).until(
            expected_conditions.visibility_of_element_located(l.error_message)
        )

        error_message = chrome.find_element(*l.error_message)
        reg_form = chrome.find_element(*l.reg_popup)
        email_input_border = reg_form.find_element(*l.email_input_border)
        pass_input_border = reg_form.find_element(*l.pass_input_border)
        pass_repeat_input_border = reg_form.find_element(*l.pass_repeat_input_border)
        red_border = "rgba(255, 105, 114, 1)"

        assert (
            error_message.text == "Ошибка"
            and email_input_border.value_of_css_property("border-bottom-color")
            == red_border
            and pass_input_border.value_of_css_property("border-bottom-color")
            == red_border
            and pass_repeat_input_border.value_of_css_property("border-bottom-color")
            == red_border
        )
