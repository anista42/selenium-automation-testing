#Test Case 15: Place Order: Register before Checkout
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
driver = webdriver.Chrome()
website= "https://automationexercise.com/"  
driver.get(website) 
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
# input_name = input("Enter your name: ")
# driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-name"]').send_keys(input_name) 
# input_email = input("Enter your Email: ")
# driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-email"]').send_keys(input_email) 
# driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-button"]').click() 

# driver.find_element(By.ID, "id_gender2").click()

# password = input("Please enter your password: ")
# driver.find_element(By.CSS_SELECTOR, "input[data-qa='password']").send_keys(password)
# from selenium.webdriver.support.ui import Select
# # Asks tester
# day = input("Enter day (1-31): ")
# month = input("Enter month (January-December): ")
# year = input("Enter year ( 1990-2025): ")
# # Fill them
# Select(driver.find_element(By.ID, "days")).select_by_visible_text(day)
# Select(driver.find_element(By.ID, "months")).select_by_visible_text(month)
# Select(driver.find_element(By.ID, "years")).select_by_visible_text(year)
# driver.find_element(By.ID, "newsletter").click()
# First_name = input("Please enter your First name: ")
# Last_name = input("Please enter your Last name: ")
# company = input("Please enter your company: ")

# Address = input("Please enter your Address: ")
# Country = input("Enter country (India-Singapore): ")
# Select(driver.find_element(By.ID, "country")).select_by_visible_text(Country)
# State = input("Enter your State: ")
# City = input("Enter your city: ")
# Zipcode = input("Enter your zipcode: ")
# Mobile_number=input("Enter your mobile_number: ")
# driver.find_element(By.CSS_SELECTOR, '[data-qa="first_name"]').send_keys(First_name)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="last_name"]').send_keys(Last_name)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="company"]').send_keys(company)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="address"]').send_keys(Address)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="state"]').send_keys(State)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="city"]').send_keys(City)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="zipcode"]').send_keys(Zipcode)    
# driver.find_element(By.CSS_SELECTOR, '[data-qa="mobile_number"]').send_keys(Mobile_number)    

# driver.find_element(By.CSS_SELECTOR, '[data-qa="create-account"]').click()       #account create vayo 

#for doing the log in 
email = input("Please enter your email: ")
driver.find_element(By.CSS_SELECTOR,'[data-qa="login-email"]').send_keys(email)
password = input("Please enter your password: ")
driver.find_element(By.CSS_SELECTOR,'[data-qa="login-password"]').send_keys(password)
driver.find_element(By.CSS_SELECTOR,'[data-qa="login-button"]').click()
def add_product(product_id):
    add_to_cart = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, f"a.add-to-cart[data-product-id='{product_id}']"))
    )
    driver.execute_script("arguments[0].scrollIntoView();", add_to_cart)

    add_to_cart.click()

    
    continue_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn.btn-success.close-modal.btn-block"))
    )
    continue_btn.click()

# Loop: ask for product id, add to cart, then ask if user wants to add another
while True:
    try:
        product_id = int(input("Please enter the product ID: "))
    except ValueError:
        print("Invalid product ID. Enter a number.")
        continue

    try:
        add_product(product_id)
        print(f"Product {product_id} added to cart.")
    except Exception as e:
        print(f"Failed to add product {product_id}: {e}")

    continue_adding = True
    while True:
        another = input("Add another product? (y/n): ").strip().lower()
        if another in ("y", "yes"):
            continue_adding = True
            break
        if another in ("n", "no"):
            continue_adding = False
            break
        print("Invalid key pressed. Please enter 'y' or 'n'.")

    if not continue_adding:
        break

    # ensure product listings are visible before next add
    driver.get(website)
    time.sleep(1)
driver.find_element(By.CSS_SELECTOR, "a[href='/view_cart']").click()
proceed_to_checkout = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//*[@id='do_action']/div[1]/div/div/a"))
)
proceed_to_checkout.click()
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
text_area = input("Please do comment about the products: ")
driver.find_element(By.NAME, "message").send_keys(text_area)

driver.find_element(By.CSS_SELECTOR, "a[href='/payment']").click()

Name_on_card = input("Please enter your name_on_card: ")
card_number = input("Please enter your card_number: ")
cvc = input("Please enter your cvc: ")
exp_month = input("Please enter expiration month (MM): ")
exp_year = input("Please enter expiration year (YYYY): ")
driver.find_element(By.CSS_SELECTOR, "input.form-control").send_keys(Name_on_card)

driver.find_element(By.NAME, "card_number").send_keys(card_number)
driver.find_element(By.NAME, "cvc").send_keys(cvc)

driver.find_element(By.NAME, "expiry_month").send_keys(exp_month)
driver.find_element(By.NAME, "expiry_year").send_keys(exp_year)
driver.find_element(By.CSS_SELECTOR, '[data-qa="pay-button"]').click()  
#for deletion of account 
driver.find_element(By.CSS_SELECTOR, "a[href='/delete_account']").click()
#clicking continue button at last 
driver.find_element(By.CSS_SELECTOR,'[data-qa="continue-button"]').click()

time.sleep(5)    
driver.quit()























