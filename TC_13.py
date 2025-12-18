#Test Case 13: Verify Product quantity in Cart
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, "a[href='/product_details/1']").click()
quantity=  input("Enter the quantity you want to add: ")

driver.find_element(By.ID, "quantity").click()
driver.find_element(By.ID, "quantity").clear()
driver.find_element(By.ID, "quantity").send_keys(quantity)
button = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/span/button'))
 )
button.click()

view_cart = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//*[@id='cartModal']/div/div/div[2]/p[2]/a"))
)
view_cart.click()

time.sleep(5)    
driver.quit()
#completed





