#Test Case 21: Add review on product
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
product_view = input("Enter product number to view: ")

driver.find_element( By.XPATH, f"//a[@href='/product_details/{product_view}']").click()
time.sleep(2)
Name= input("Enter your name: ")
driver.find_element(By.ID, "name").send_keys(Name)
Email_adress= input("Enter your Email_adress: ")
driver.find_element(By.ID, "email").send_keys(Email_adress)
Review= input("Give your review: ")
driver.find_element(By.ID, "review").send_keys(Review)

driver.find_element(By.ID, "button-review").click()

time.sleep(10)
driver.quit()

