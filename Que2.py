from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

o= ChromeOptions()
o.add_experimental_option("detach",True)
# o.add_argument('--headless')
driver = Chrome(options=o)
driver.maximize_window()
driver.get("https://www.saucedemo.com/")
driver.implicitly_wait(10)
wait = WebDriverWait(driver, 10)
user = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='user-name']")))
user.send_keys("standard_user")
passwd = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='password']")))
passwd.send_keys("secret_sauce")
login = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='login-button']")))
login.click()
title = wait.until(EC.visibility_of_element_located((By.XPATH,"//span[@class='title']")))
print(title.text)
driver.quit()
