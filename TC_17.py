#Test Case 17: Remove Products From Cart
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

# ---------------------------
# ADD PRODUCT LOOP
# ---------------------------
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

    another = input("Add another product? (y/n): ").strip().lower()
    if another == "n":
        break

# ---------------------------
# NOW GO TO CART PAGE
# ---------------------------
driver.find_element(By.CSS_SELECTOR, "a[href='/view_cart']").click()
time.sleep(2)

# ---------------------------
# DELETE PRODUCT LOOP
# ---------------------------
while True:
    product_name = input("Enter the product name to delete: ").strip()

    try:
        row = driver.find_element(By.XPATH, f"//a[text()='{product_name}']/ancestor::tr")

        row.find_element(By.XPATH, ".//a[@class='cart_quantity_delete']").click()
        print(f"Product '{product_name}' removed from cart.")
        time.sleep(10)

    except Exception as e:
        print(f"Could not delete '{product_name}'. It may not exist. Error: {e}")

    another = input("Delete another product? (y/n): ").strip().lower()
    if another == "n":
        print("Done deleting products.")
        break

time.sleep(10)
driver.quit()












