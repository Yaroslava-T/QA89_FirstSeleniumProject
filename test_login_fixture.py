import pytest               # импортирует pytest для создания и запуска тестов
from selenium import webdriver      # импортирует webdriver для управления браузером
from selenium.webdriver.common.by import By     # импортирует By для поиска элементов разными способами

URL = "https://telranedu.pages.dev/login"       # сохраняет адрес страницы Login
# @pytest.fixture — это декоратор, который помечает функцию как фикстуру. Фикстура готовит для теста то, что ему нужно,
# например данные пользователя или браузер для Selenium. Когда pytest видит параметр username у теста,
# он находит фикстуру с таким же именем, вызывает её и передаёт результат в тест.
# Эту же фикстуру можно использовать в других тестах.
@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()                                   # запускает браузер Chrome
    driver.get(URL)                                               # открывает страницу Login

    yield driver        # передаёт объект driver в тест и ставит fixture на паузу
    # yield в фикстуре pytest передаёт значение тесту и приостанавливает фикстуру.
    # После теста pytest продолжит фикстуру со следующей строки.
    driver.quit()       # после завершения теста закрывает браузер


def test_login_page(driver_browser):                              # получает driver из fixture driver_browser
    element = driver_browser.find_element(By.NAME, 'email')       # ищет поле с атрибутом name="email"
    assert element.is_displayed()                                 # проверяет, что поле email отображается на странице