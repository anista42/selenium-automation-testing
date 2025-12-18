 # Test Case 18: View Category Products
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

women_category = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//*[@id='accordian']/div[1]/div[1]/h4/a/span/i"))
    )
driver.execute_script("arguments[0].scrollIntoView();", women_category)

women_category.click()

category_1=WebDriverWait(driver, 20).until(
     EC.element_to_be_clickable((By.XPATH, "//a[@href='/category_products/1']"))
     )
category_1.click()     
driver.back()
category_2=WebDriverWait(driver, 20).until(
     EC.element_to_be_clickable((By.XPATH, "//a[@href='/category_products/2']"))
     )
category_2.click() 
driver.back()

wait = WebDriverWait(driver, 10)

Men_category = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//*[@id='accordian']/div[2]/div[1]/h4/a/span/i"))
    )
driver.execute_script("arguments[0].scrollIntoView();", Men_category)
Men_category.click()

category_3=WebDriverWait(driver, 20).until(
     EC.element_to_be_clickable((By.XPATH, "//a[@href='/category_products/3']"))
     )
category_3.click() 

# driver.find_element(By.XPATH, "//a[@href='/category_products/3']").click()

time.sleep(10)
driver.quit()











