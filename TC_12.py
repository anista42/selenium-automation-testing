#Test Case 12: Add Products in Cart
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
driver.find_element(By.CSS_SELECTOR, "a[href='/']").click()
driver.find_element(By.CSS_SELECTOR, "a[href='/products']").click()
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "a.add-to-cart[data-product-id='1']"))
)

driver.find_element(By.CSS_SELECTOR, "a.add-to-cart[data-product-id='1']").click()

button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="cartModal"]/div/div/div[3]/button'))
)
button.click()

actions = ActionChains(driver)
#firstproduct 
first_product = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "/html/body/section[2]/div/div/div[2]/div[1]/div[2]/div/div[1]/div[2]")
    )
)
actions.move_to_element(first_product).perform()       
#nowaddtocart
button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[1]/div[2]/div/a'))
)
button.click()  
button= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//*[@id='cartModal']/div/div/div[3]/button"))
    )
button.click()
#secondproduct 
second_product = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "/html/body/section[2]/div/div/div[2]/div/div[3]/div/div[1]/div[2]")
    )
)
actions.move_to_element(second_product).perform()       
#nowaddtocart
button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/section[2]/div/div/div[2]/div/div[3]/div/div[1]/div[2]/div/a'))
)
button.click()
#viewcart
button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="cartModal"]/div/div/div[2]/p[2]/a/u'))
)
button.click()
                 
time.sleep(5)    
driver.quit()

#completed




