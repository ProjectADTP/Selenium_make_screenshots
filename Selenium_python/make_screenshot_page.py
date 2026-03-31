#Импорт модуля time и datetime для работы с задержками и временем
import datetime
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
#Импорт констант с данными конфигурационных файлов, локаторов, параметров тестов
from constants_data import CONFIG, LOCATORS, TEST_CASES


def try_to_authorization(test_case, driver):
    # Заполнение поля логина
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['username'],
        test_case.get('login')
    )
    # Заполнение поля пароля
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['password'],
        test_case.get('password')
    )

    # Нажатие на клавишу Enter для авторизации
    driver.find_element(*LOCATORS.get('login_page')['login_button'][0]).send_keys(Keys.ENTER)
    # Вывод сообщения в консоль
    print(f"Клавиша ENTER нажата")
    time.sleep(5) # Задержка перед выполнением следующей команды

    # Проверка совпадения текущего адреса страницы с адресом страницы списка товаров
    assert driver.current_url == CONFIG['expected_inventory_url'], \
        f"URL не совпадает!\nОжидался: {CONFIG['expected_inventory_url']}, получен: {driver.current_url}"

    # Проверка что страница загружена
    actual_text = driver.find_element(*LOCATORS['products_page']['title']).text
    assert actual_text == 'Products', \
        f"Ошибка! Ожидался текст: '{'Products'}', получен: '{actual_text}"


def fill_in_the_fields(driver, locator, field_value):
    # Установка значения в поле по локатору
    field = driver.find_element(*locator[0])
    # Выделяем всё поле
    field.send_keys(Keys.CONTROL + 'a')
    print(f"Выделяем поле {locator[1]}")
    #Удаляем содержимое поля
    field.send_keys(Keys.DELETE)
    print(f"Очищаем поле {locator[1]}")
    # Ввод значений в поле
    field.send_keys(field_value)
    # Вывод сообщения в консоль
    print(f"Поле \"{locator[1]}\" заполнено, данными: {field.get_attribute('value')}")
    time.sleep(1) # Задержка перед выполнением следующей команды


def make_screenshot(driver):
    # Создание имени скриншота с указанием текущей даты
    screenshot_name = (
            'screenshot.png' +
            datetime.datetime.now().strftime("_%Y.%m.%d-%H.%M.%S") +
            '.png'
    )
    # Сохранение скриношта с указанным именем в папке "Screenshots"
    driver.save_screenshot(f'{CONFIG.get('screenshot_folder_name')}\\' + screenshot_name)
    #Вывод сообщения в консоль
    print(f"Скриншот \"{screenshot_name}\" сохранён в папке "
          f"\"{CONFIG.get('screenshot_folder_name')}\"\n")


def main(): # Основная программа
    #Установка параметров (опций) работы с драйвером
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    # Получение web драйвера браузера Chrome
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )

    # Переход на указанную страницу в браузере
    driver.get(CONFIG.get('base_url'))
    # Установка размера окна браузера в разрешение 1920x1080 (FHD)
    driver.set_window_size(*CONFIG.get('window_size'))
    print("Сайт открыт")
    #Авторизация на странице с корректными даными
    try_to_authorization(next((data for data in TEST_CASES if data['name'] == 'Correct_data'), None), driver)
    # Вывод сообщения в консоль
    print(f"\nАвторизация пройдена!\n")

    make_screenshot(driver)

    driver.quit() # Закрытие браузера
    print("Сайт закрыт")  # Вывод сообщения в консоль


if __name__ == '__main__':
    main()