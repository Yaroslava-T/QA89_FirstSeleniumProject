from selenium import webdriver                                      # импортирует webdriver для управления браузером
from selenium.webdriver.common.by import By                         # импортирует By для выбора стратегии поиска элементов

URL = "https://telranedu.pages.dev/login"                            # сохраняет адрес страницы Login в переменную

def test_login_page():
    driver = webdriver.Chrome()                                      # запускает браузер Chrome

    try:
        driver.get(URL)                                              # открывает страницу Login
        element = driver.find_element(By.NAME, 'email')              # ищет поле с атрибутом name="email"
        assert element.is_displayed()                                # проверяет, что поле email отображается на странице

    finally:
        driver.quit()                                                # закрывает браузер после выполнения теста


def test_login_button_is_displayed():
    driver = webdriver.Chrome()                                      # запускает браузер Chrome

    try:
        driver.get(URL)                                              # открывает страницу Login
        button_login = driver.find_element(By.XPATH, "//button[text()='Login']")   # ищет кнопку с текстом Login
        assert button_login.is_displayed()                            # проверяет, что кнопка Login отображается на странице

    finally:
        driver.quit()                                                # закрывает браузер после выполнения теста


def test_registration_button_is_displayed():
    driver = webdriver.Chrome()                                      # запускает браузер Chrome

    try:
        driver.get(URL)                                              # открывает страницу Login
        button_reg = driver.find_element(By.XPATH, "//button[text()='Registration']")   # ищет кнопку с текстом Registration
        assert button_reg.is_displayed()                              # проверяет, что кнопка Registration отображается на странице

    finally:
        driver.quit()                                                # закрывает браузер после выполнения теста


def test_login_button_is_enabled():
    driver = webdriver.Chrome()                                      # запускает браузер Chrome

    try:
        driver.get(URL)                                              # открывает страницу Login
        button_login = driver.find_element(By.XPATH, "//button[text()='Login']")   # ищет кнопку с текстом Login
        assert button_login.is_enabled()                              # проверяет, что кнопка Login активна и доступна для нажатия

    finally:
        driver.quit()                                                # закрывает браузер после выполнения теста