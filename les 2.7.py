from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


browser = webdriver.Chrome()
try:
    browser.get("https://suninjuly.github.io/explicit_wait2.html")


    WebDriverWait(browser, 15).until(EC.text_to_be_present_in_element((By.ID, "price"), "$100"))


    browser.find_element(By.ID, "book").click()


    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)


    input_field = browser.find_element(By.ID, "answer")
    input_field.send_keys(y)


    browser.find_element(By.ID, "solve").click()


    import time
    time.sleep(10)


finally:
    browser.quit()
