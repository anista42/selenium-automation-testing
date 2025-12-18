#Test Case 20: Search Products and Verify Cart After Login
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
driver.find_element(By.CSS_SELECTOR, "a[href='/products']").click()
search_product=input("Enter the product you want to search: ")
driver.find_element(By.ID,"search_product").send_keys(search_product)
driver.find_element(By.XPATH, "//*[@id='submit_search']/i").click()
# 8. Add searched products to cart


time.sleep(10)
driver.quit()











