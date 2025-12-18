#Test Case 5: Register with existing email
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

driver = webdriver.Chrome()


website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
#4. Click on 'Signup / Login' button
driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

user_name = input("Please enter your name: ")
user_email = input("Please enter your email: ")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-name']").send_keys(user_name)
driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-email']").send_keys(user_email)

WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-qa='signup-button']"))).click()


time.sleep(10)    




# import time
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options

# driver = webdriver.Chrome()


# website= "https://automationexercise.com/"  
# driver.get(website) 
# driver.maximize_window()s
# #4. Click on 'Signup / Login' button
# driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

# user_name = input("Please enter your name: ")
# user_email = input("Please enter your email: ")
# driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-name']").send_keys(user_name)
# driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-email']").send_keys(user_email)

# WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-qa='signup-button']"))).click()


# time.sleep(10)