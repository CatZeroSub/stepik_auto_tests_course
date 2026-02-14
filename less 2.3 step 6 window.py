from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/redirect_accept.html")

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser.find_element(By.CSS_SELECTOR, ".trollface.btn.btn-primary").click()

    browser.switch_to.window(browser.window_handles[1])

    value = browser.find_element(By.ID, "input_value")
    x = value.text
    y = calc(x)

    browser.find_element(By.ID, 'answer').send_keys(y)

    browser.find_element(By.CSS_SELECTOR, 'button.btn.btn-primary').click()

    time.sleep(3)
finally:
    browser.quit()