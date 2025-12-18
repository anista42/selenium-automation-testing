from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, "a[href='/']").click()
driver.find_element(By.CSS_SELECTOR, "a[href='/view_cart']").click()
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
email_address = input("Enter the Email_address: ")
email_box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Your email address']"))
)
email_box.send_keys(email_address)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


#correct


time.sleep(10)    
driver.quit()