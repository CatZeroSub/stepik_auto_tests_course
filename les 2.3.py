import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


browser = webdriver.Chrome()
try:
    browser.get("https://suninjuly.github.io/execute_script.html")


    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)


    input_value = browser.find_element(By.ID, "answer")
    browser.execute_script("arguments[0].click();", x_element)
    input_value.send_keys(y)

    checkbox = browser.find_element(By.ID, "robotCheckbox")
    browser.execute_script("arguments[0].click();", checkbox)


    radiubutton = browser.find_element(By.ID, "robotsRule")
    browser.execute_script("arguments[0].click();", radiubutton)


    buttin_submit = browser.find_element(By.CSS_SELECTOR, ".btn.btn-primary")
    browser.execute_script("arguments[0].click();", buttin_submit)


    time.sleep(5)

finally:
    browser.quit()