#Test Case 8: Verify All Products and product detail page

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()

#4. Click on 'products' button
driver.find_element(By.CSS_SELECTOR, "a[href='/products']").click()
#7. Click on 'View Product' of first product
driver.find_element(By.CSS_SELECTOR, "a[href='/product_details/1']").click()

time.sleep(10)    

driver.quit()