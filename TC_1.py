#Test Case 1: Register User 
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"   #2 ques,3 completed
driver.get(website) 
driver.maximize_window()
#Click on 'Signup / Login' button
driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

#Verify 'New User Signup!' is visible
#6. Enter name and email address
driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-name']").send_keys("Anista Amatya")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-email']").send_keys("aneestaamatya@gmail.com")
#7. Click 'Signup' button
driver.find_element(By.CSS_SELECTOR, "button[data-qa='signup-button']").click()
#8. Verify that 'ENTER ACCOUNT INFORMATION' is visible
#9. Fill details: Title, Name, Email, Password, Date of birth
driver.find_element(By.ID, "id_gender2").click()
driver.find_element(By.ID, "password").send_keys("MyStrongPassword123")
driver.find_element(By.ID, "days").send_keys("8")
driver.find_element(By.ID, "months").send_keys("January")
driver.find_element(By.ID, "years").send_keys("2002")
driver.find_element(By.ID, "newsletter").click()
driver.find_element(By.ID, "optin").click()
#12. Fill details: First name, Last name, Company, Address, Address2, Country, State, City, Zipcode, Mobile Number
driver.find_element(By.CSS_SELECTOR, "input[data-qa='first_name']").send_keys("Anista")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='last_name']").send_keys("Amatya")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='company']").send_keys("Cypherauth")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='address']").send_keys("Kathmandu")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='address2']").send_keys("Nepal")
driver.find_element(By.CSS_SELECTOR, "select[data-qa='country']").send_keys("Canada")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='state']").send_keys("Bagmati")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='city']").send_keys("Kathmandu")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='zipcode']").send_keys("44600")
driver.find_element(By.CSS_SELECTOR, "input[data-qa='mobile_number']").send_keys("9800000000")
#13. Click 'Create Account button'
driver.find_element(By.CSS_SELECTOR, "button[data-qa='create-account']").click()


time.sleep(10)    

#acc del is visible manualy !!!!!