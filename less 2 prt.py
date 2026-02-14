from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

browser = webdriver.Chrome()

browser.get('https://suninjuly.github.io/math.html')

try:

    x = browser.find_element(By.CSS_SELECTOR, "#input_value").text
    y = calc(x)

    browser.find_element(By.CSS_SELECTOR, "input#answer.form-control[type='text']").send_keys(y)
    browser.find_element(By.CSS_SELECTOR, "#robotCheckbox").click()
    robots_rule = browser.find_element(By.CSS_SELECTOR, "#robotsRule").click()
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(10)

finally:

    browser.quit()