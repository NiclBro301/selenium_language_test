import time


def test_add_to_basket_button_is_present(browser):
    """
    Проверяет, что страница товара содержит кнопку добавления в корзину.
    Тест использует параметр language для установки языка интерфейса.
    """
    # Открываем страницу товара
    product_url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(product_url)

    # Пауза для визуальной проверки текста на кнопке
    # Для проверки французского языка запустите: pytest --language=fr test_items.py
    time.sleep(30)

    # Проверяем наличие кнопки добавления в корзину
    # Используем CSS-селектор, который уникален для этой страницы
    add_to_basket_button = browser.find_elements_by_css_selector(
        "button.btn-add-to-basket"
    )

    # Assert: кнопка должна присутствовать на странице
    assert len(add_to_basket_button) > 0, (
        "Add to basket button is not found on the product page"
    )

    # Дополнительно можно проверить, что кнопка видима и активна
    assert add_to_basket_button[0].is_displayed(), (
        "Add to basket button is not visible"
    )
    assert add_to_basket_button[0].is_enabled(), (
        "Add to basket button is not enabled"
    )