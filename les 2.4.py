import os
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

current_dir = os.path.abspath(os.path.dirname(__file__))
file_path = os.path.join(current_dir, "file.txt")

browser = webdriver.Chrome()
try:

    browser.get("http://suninjuly.github.io/file_input.html")


    browser.find_element(By.NAME, "firstname").send_keys("Артем")
    browser.find_element(By.NAME, "lastname").send_keys("Котов")
    browser.find_element(By.NAME, "email").send_keys("Kotov@example.com")
    browser.find_element(By.ID, "file").send_keys(file_path)
    browser.find_element(By.CSS_SELECTOR,".btn.btn-primary").click()

    time.sleep(5)
finally:
    browser.quit()