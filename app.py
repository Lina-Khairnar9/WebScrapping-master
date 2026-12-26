from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://google.com")
time.sleep(2)

# Fetch the search input box using its permanent 'name' attribute
user_input = driver.find_element(By.NAME, "q")
user_input.send_keys("CampusX")
time.sleep(1)

user_input.send_keys(Keys.ENTER)
time.sleep(3)

# Click the first search result link
link = driver.find_element(By.CSS_SELECTOR, "#search a h3")
link.click()
time.sleep(3)

input("Press Enter to close the browser")
driver.quit()

