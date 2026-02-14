import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


# Функция для вычисления значения
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


# Открываем браузер и переходим на страницу
browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/get_attribute.html")

    # Находим картинку-сундук и получаем значение атрибута "valuex"
    treasure_box = browser.find_element(By.ID, "treasure")
    x = treasure_box.get_attribute("valuex")

    # Вычисляем результат функции от x
    y = calc(x)

    # Вводим ответ в текстовое поле
    input_field = browser.find_element(By.ID, "answer")
    input_field.send_keys(y)

    # Отмечаем checkbox "I'm the robot"
    checkbox = browser.find_element(By.ID, "robotCheckbox")
    checkbox.click()

    # Выбираем radiobutton "Robots rule!"
    radiobutton = browser.find_element(By.ID, "robotsRule")
    radiobutton.click()

    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()

    # Задержка, чтобы скопировать результат из alert
    time.sleep(10)

finally:
    browser.quit()