#Test Case 25:  Verify Scroll Up using 'Arrow' button and Scroll Down functionality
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
time.sleep(4)

driver.find_element(By.XPATH, "//*[@id='scrollUp']/i").click()


time.sleep(10)
driver.quit()











