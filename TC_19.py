# Test Case 19: View & Cart Brand Products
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

polo_brand = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/brand_products/Polo']"))
    )
driver.execute_script("arguments[0].scrollIntoView();", polo_brand)

polo_brand.click()
HandM_brand = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/brand_products/H&M']"))
    )
driver.execute_script("arguments[0].scrollIntoView();", HandM_brand)

HandM_brand.click()

time.sleep(10)
driver.quit()











