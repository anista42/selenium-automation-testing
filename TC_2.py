#TC 2
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
#4. Click on 'Signup / Login' button

driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
#6. Enter correct email address and password
driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-email']").send_keys("aneestaamatya@gmail.com") 
driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']").send_keys("MyStrongPassword123") 
driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']").click()
driver.find_element(By.CSS_SELECTOR, "a[href='/delete_account']").click()

time.sleep(10)    
