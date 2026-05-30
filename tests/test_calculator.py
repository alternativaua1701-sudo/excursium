import pytest

def test_calculator_valid_range(driver):
    """Проверка работы калькулятора в допустимом диапазоне."""
    from pages.excursions_list_page import ExcursionsListPage
    from pages.excursion_detail_page import ExcursionDetailPage

    # Переходим на страницу экскурсии
    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    list_page = ExcursionsListPage(driver)
    list_page.find_elements(list_page.EXCURSION_CARD)[0].click() # Кликаем первую экскурсию

    detail_page = ExcursionDetailPage(driver)
    min_pers = detail_page.get_min_persons()
    max_pers = detail_page.get_max_persons()

    # Тестируем среднее значение диапазона
    valid_value = (min_pers + max_pers) // 2
    detail_page.set_persons(valid_value)
    price = detail_page.calculate_price()
    assert price > 0, "Цена не рассчитана"

def test_calculator_discount(driver):
    """Проверка расчета скидки в калькуляторе."""
    from pages.excursions_list_page import ExcursionsListPage
    from pages.excursion_detail_page import ExcursionDetailPage

    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    list_page = ExcursionsListPage(driver)
    list_page.find_elements(list_page.EXCURSION_CARD)[0].click()

    detail_page = ExcursionDetailPage(driver)
    price_without_discount = detail_page.calculate_price(detail_page.get_max_persons())

    # Применяем скидку (если есть такая кнопка/опция)
    detail_page.apply_discount_if_exists()

    price_with_discount = detail_page.get_total_price()
    assert price_with_discount < price_without_discount, "Скидка не применена"