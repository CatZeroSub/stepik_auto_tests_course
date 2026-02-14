from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time




browser = webdriver.Chrome()
#browser.get("https://suninjuly.github.io/registration1.html") #Тест по данной ссылке должен быть успешным
#browser.get("https://suninjuly.github.io/registration2.html") #Тест по данной ссылке должен упасть


browser.find_element(By.CSS_SELECTOR, "input[placeholder='Input your first name']").send_keys('Artem')
browser.find_element(By.CSS_SELECTOR, "input[placeholder='Input your last name'] ").send_keys('Kotov')
browser.find_element(By.CSS_SELECTOR, "input[placeholder='Input your email']").send_keys('Kotov@example.ru')
browser.find_element(By. CSS_SELECTOR, "input[placeholder='Input your phone:']").send_keys('89177777777')
browser.find_element(By. CSS_SELECTOR, "input[placeholder='Input your address:']").send_keys('Moscow')
browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(3)
browser.quit()
