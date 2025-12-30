import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    """Добавление параметра language в командную строку."""
    parser.addoption(
        '--language',
        action='store',
        default='en',
        help='Choose language: en, es, fr, etc.'
    )


@pytest.fixture(scope="function")
def browser(request):
    """Фикстура для инициализации браузера с выбранным языком."""
    # Получаем значение параметра language
    user_language = request.config.getoption("language")

    # Настраиваем опции Chrome
    options = Options()
    options.add_experimental_option(
        'prefs',
        {'intl.accept_languages': user_language}
    )

    # Инициализируем браузер с настройками
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    # Закрываем браузер после теста
    browser.quit()