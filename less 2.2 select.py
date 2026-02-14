from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/selects1.html')

    num1 = browser.find_element(By.ID, 'num1')
    num2 = browser.find_element(By.ID, 'num2')

    result = int(num1.text) + int(num2.text)

    select = Select(browser.find_element(By.ID, 'dropdown'))
    select.select_by_value(str(result))

    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(3)
finally:

    browser.quit()

