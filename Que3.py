from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

o= ChromeOptions()
o.add_experimental_option("detach",True)
# o.add_argument('--headless')
driver = Chrome(options=o)
driver.maximize_window()
driver.get("https://www.shine.com/registration/")
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//input[@id='id_file']").send_keys(r"C:\\Users\\Akshayyy\\Downloads\\AkshayKhatri2134.pdf")
driver.quit()
