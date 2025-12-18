#Test Case 9: Search Product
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

# # Hide unwanted Chrome messages
# options = Options()
# options.add_experimental_option("excludeSwitches", ["enable-logging"])

# # Start Chrome
# driver = webdriver.Chrome(options=options)

#4. Click on 'products' button
driver.find_element(By.CSS_SELECTOR, "a[href='/products']").click()
#6. Enter product name in search input and click search button
product_name = input("Enter the Product name: ")
search_box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "search_product"))
)
search_box.send_keys(product_name)

driver.find_element(By.CSS_SELECTOR, "button[type='button']").click()




time.sleep(10)    

driver.quit()
#correct