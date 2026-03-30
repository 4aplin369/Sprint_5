from selenium.webdriver.common.by import By


class Locators:
    login_button = By.XPATH, ".//button[text()='Вход и регистрация']"
    no_account_button = By.XPATH, ".//button[text()='Нет аккаунта']"

    # registration popup
    reg_popup = By.XPATH, ".//form[@class='popUp_shell__LuyqR']"
    email_reg_input = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='email']",
    )
    pass_reg_input = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='password']",
    )
    pass_reg_repeat_input = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='submitPassword']",
    )
    submit_reg_button = (
        By.XPATH,
        ".//button[@type='submit' and text()='Создать аккаунт']",
    )
    error_message = By.XPATH, ".//span[@class='input_span__yWPqB']"
    email_input_border = By.XPATH, ".//div[contains(@class, 'input_inputError') and .//input[@name='email']]"
    pass_input_border = By.XPATH, ".//div[contains(@class, 'input_inputError') and .//input[@name='password']]"
    pass_repeat_input_border = By.XPATH, ".//div[contains(@class, 'input_inputError') and .//input[@name='submitPassword']]"

    # login popup

    email_login_input = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='email']",
    )
    pass_login_input = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='password']",
    )
    submit_button_login = By.XPATH, ".//button[@type='submit' and text()='Войти']"

    # header main page

    user_name = By.XPATH, ".//h3[@class='profileText name']"
    user_avatar = By.XPATH, ".//button[@class='circleSmall']"
    exit_button = By.XPATH, ".//button[@class='spanGlobal btnSmall' and text()='Выйти']"
    add_ad_button = (
        By.XPATH,
        ".//button[contains(@class, 'buttonPrimary inButtonText') and text()='Разместить объявление']",
    )
    need_login_popup = By.XPATH, ".//form[@class='popUp_shell__LuyqR']"
    need_login_text = (
        By.XPATH,
        ".//h1[text()='Чтобы разместить объявление, авторизуйтесь']",
    )

    # add ad page

    ad_name = By.XPATH, ".//input[@name='name']"
    ad_text = By.XPATH, ".//textarea[@name='description']"
    ad_price = (
        By.XPATH,
        ".//input[contains(@class, 'input_inputStandart') and @name='price']",
    )
    ad_city_dropdown_open_button = By.CSS_SELECTOR, "input[name='city'] + button"
    ad_city_dropdown_list_element = By.XPATH, ".//span[contains(@class, 'dropDownMenu_textColor') and text()='Санкт-Петербург']"
    ad_category_dropdown_open_button = By.CSS_SELECTOR, "input[name='category'] + button"
    ad_category_dropdown_list_element = (
        By.XPATH,
        ".//span[contains(@class, 'dropDownMenu_textColor') and text()='Хобби']",
    )
    ad_radiobutton_bu = By.XPATH, ".//div[@class='radioUnput_inputActive__eC-HY']"
    ad_publish_button = (
        By.XPATH,
        ".//button[contains(@class, 'buttonPrimary inButtonText') and @type='submit']",
    )

    # user page

    ad_title = By.CSS_SELECTOR, "div.about>h2.h2"
    ad_city = By.XPATH, ".//div[@class='card']/div/div[@class='about']/h3"
    page_title = By.CSS_SELECTOR, ".h1.h1.zeroMargin"
    arrow_right_button = (
        By.XPATH,
        ".//button[@class='arrowButton arrowButton--right undefined']",
    )
