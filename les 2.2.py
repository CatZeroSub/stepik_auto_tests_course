from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

try:
    link = 'https://suninjuly.github.io/selects1.html'
    browser = webdriver.Chrome()
    browser.get(link)

    num1 = browser.find_element(By.ID, 'num1')
    num2 = browser.find_element(By.ID, 'num2')

    a = int(num1.text)
    b = int(num2.text)
    result = a + b

    select_sum = Select(browser.find_element(By.CSS_SELECTOR, '#dropdown'))
    select_sum.select_by_value(str(result))

    button_submit = browser.find_element(By.CSS_SELECTOR, ".btn.btn-default")
    button_submit.click()

    time.sleep(2)

finally:
    browser.quit()