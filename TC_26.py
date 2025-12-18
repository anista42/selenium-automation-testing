#Test Case 26: Verify Scroll Up without 'Arrow' button and Scroll Down functionality
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
# driver.find_element(By.CSS_SELECTOR, "a[href='/products']").click()
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(5)

driver.execute_script("window.scrollTo(0, 0);")
time.sleep(5)

print("Test Case 26 Passed Successfully")

time.sleep(10)
driver.quit()




















