import src.data as data

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.helpers import TestHelpers as h
from src.locators import Locators as l


class TestCreateAd:
    def test_create_ad_no_login(self, chrome):

        chrome.find_element(*l.add_ad_button).click()

        WebDriverWait(chrome, 5).until(
            expected_conditions.visibility_of_element_located(l.need_login_popup)
        )

        need_login_text = chrome.find_element(*l.need_login_text)

        assert need_login_text.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_logged_in_user(self, chrome, login):

        login
        new_name = str(h.genetated_new_ad_name())

        chrome.find_element(*l.add_ad_button).click()
        ad_name = WebDriverWait(chrome, 5).until(
            expected_conditions.visibility_of_element_located(l.ad_name)
        )
        chrome.execute_script("arguments[0].scrollIntoView();", ad_name)
        ad_name.send_keys(new_name)
        chrome.find_element(*l.ad_price).send_keys(100)

        chrome.find_element(*l.ad_text).send_keys("Test text")

        chrome.find_element(*l.ad_category_dropdown_open_button).click()

        chrome.find_element(*l.ad_category_dropdown_list_element).click()
        chrome.find_element(*l.ad_city_dropdown_open_button).click()

        chrome.find_element(*l.ad_city_dropdown_list_element).click()
        chrome.find_element(*l.ad_radiobutton_bu).click()
        chrome.find_element(*l.ad_publish_button).click()
        chrome.get(data.PROFILE_URL)
        WebDriverWait(chrome, 15).until(
            expected_conditions.visibility_of_element_located(l.page_title)
        )

        while True:
            try:
                arrow_right_button = WebDriverWait(chrome, 15).until(
                    expected_conditions.element_to_be_clickable(l.arrow_right_button)
                )

                if (
                    arrow_right_button.value_of_css_property("color")
                    == "rgba(89, 87, 210, 1)"
                ):
                    arrow_right_button.click()
                else:
                    continue
            except Exception as e:
                print(f"Ошибка: {e}")
                break
        ad_titles = WebDriverWait(chrome, 25).until(
            expected_conditions.visibility_of_any_elements_located(l.ad_title)
        )

        ad_city = chrome.find_elements(*l.ad_city)

        assert ad_titles[-1].text == new_name
        assert ad_city[-1].text == "Санкт-Петербург"


# Создание объявления неавторизованным пользователем
# Что нужно сделать:
# Нажать кнопку «Разместить объявление».
# Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».

# Создание объявления авторизованным пользователем
# Что нужно сделать:
# Авторизоваться под заранее созданным пользователем.
# Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
# Выбрать из Dropdown «Категорию» и «Город».
# Выбрать RabioButton «Состояние товара».
# Нажать кнопку «Опубликовать».
# Перейти в профиль пользователя.
# Проверить: в блоке «Мои объявления» отображается созданное объявление.
