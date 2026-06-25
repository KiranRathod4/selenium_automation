import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.maximize_window()

links = driver.find_elements('tag name', 'a')
images = driver.find_elements('tag name', 'img')
buttons = driver.find_elements('tag name', 'button')
frames = driver.find_elements('tag name', 'iframe')

print('links:',len(links))
print('images:',len(images))
print('buttons:',len(buttons))
print('frames:',len(frames))
time.sleep(5)