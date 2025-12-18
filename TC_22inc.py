#Test Case 22: Add to cart from Recommended items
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
# 3. Scroll to bottom of page
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

# 4. Verify 'RECOMMENDED ITEMS' are visible
recommended = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "//h2[text()='recommended items']"))
)
print("Recommended items are visible")

# 5. Click on 'Add To Cart' on recommended product
add_to_cart = driver.find_element(By.XPATH, "(//div[@id='recommended-item-carousel']//a[text()='Add to cart'])[1]")
add_to_cart.click()

# 6. Click on 'View Cart' button
view_cart = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//u[text()='View Cart']"))
)
view_cart.click()

# 7. Verify product is displayed in cart page
cart_product = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "//tr[@id='product-1']"))
)
print("Product is displayed in cart")



time.sleep(4)
    