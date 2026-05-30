import pytest


# Тесты фильтрации
def test_filter_by_single_criterion(driver):
    """Проверка фильтрации по одному критерию."""
    from pages.excursions_list_page import ExcursionsListPage

    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions_page = ExcursionsListPage(driver)

    # Применяем фильтр (например, 'Историческая экскурсия')
    excursions_page.apply_filter_by_name("Историческая экскурсия")

    # Проверяем, что остались только подходящие экскурсии
    assert excursions_page.has_excursion_with_title("Экскурсия по Кремлю"), \
        "Фильтр не сработал: экскурсия отсутствует в списке."


def test_filter_by_multiple_criteria(driver):
    """Проверка фильтрации по нескольким критериям одновременно."""
    from pages.excursions_list_page import ExcursionsListPage

    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions_page = ExcursionsListPage(driver)

    # Применяем два фильтра (например, 'Историческая' и 'Архитектурная')
    excursions_page.apply_filter_by_name("Историческая экскурсия")
    excursions_page.apply_filter_by_name("Архитектурная экскурсия")

    # Проверяем, что осталась нужная экскурсия
    assert excursions_page.has_excursion_with_title("История архитектуры Москвы"), \
        "Фильтр не сработал: экскурсия отсутствует в списке."


# Тесты избранного
def test_add_remove_favorite(driver):
    """Проверка добавления и удаления экскурсии в избранное."""
    from pages.excursions_list_page import ExcursionsListPage

    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions_page = ExcursionsListPage(driver)

    # Добавляем экскурсию в избранное
    excursions_page.add_excursion_to_favorite("Экскурсия по Красной площади")

    # Проверяем, что кнопка изменилась на "Удалить из избранного"
    unfavorite_btn = excursions_page.find_element(excursions_page.REMOVE_FROM_FAVORITE_BUTTON)
    assert unfavorite_btn.is_displayed(), "Кнопка 'Удалить из избранного' не появилась."

    # Удаляем экскурсию из избранного
    excursions_page.remove_excursion_from_favorite("Экскурсия по Красной площади")

    # Проверяем, что кнопка вернулась обратно
    favorite_btn = excursions_page.find_element(excursions_page.ADD_TO_FAVORITE_BUTTON)
    assert favorite_btn.is_displayed(), "Кнопка 'Добавить в избранное' не появилась снова."


# Дополнительно: тест сохранения избранного после перезагрузки страницы
def test_favorite_persistence_after_reload(driver):
    """Проверка, сохраняется ли избранное после обновления страницы."""
    from pages.excursions_list_page import ExcursionsListPage

    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions_page = ExcursionsListPage(driver)

    # Добавляем экскурсию в избранное
    excursions_page.add_excursion_to_favorite("Экскурсия по Красной площади")

    # Обновляем страницу
    driver.refresh()

    # Проверяем, что экскурсия всё ещё в избранном
    unfavorite_btn = excursions_page.find_element(excursions_page.REMOVE_FROM_FAVORITE_BUTTON)
    assert unfavorite_btn.is_displayed(), "Избранное не сохранилось после перезагрузки."