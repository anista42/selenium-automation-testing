#Test Case 7: Verify Test Cases Page

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()

#4. Click on 'Test Cases' button
driver.find_element(By.CSS_SELECTOR, "a[href='/test_cases']").click()




time.sleep(10)    

driver.quit()