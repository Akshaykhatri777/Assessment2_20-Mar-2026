from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


o= ChromeOptions()
o.add_experimental_option("detach",True)
# o.add_argument('--headless')
driver = Chrome(options=o)
driver.maximize_window()
driver.get("https://www.prokabaddi.com/")
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//a[@href='https://www.prokabaddi.com/standings']").click()
matches = driver.find_element(By.XPATH,"(//p[text()='Jaipur Pink Panthers']/../../../..//p[@class='count'])[1]").text
won = driver.find_element(By.XPATH,"(//p[text()='Jaipur Pink Panthers']/../../../..//p[@class='count'])[2]").text
lost = driver.find_element(By.XPATH,"(//p[text()='Jaipur Pink Panthers']/../../../..//p[@class='count'])[3]").text
score_diff = driver.find_element(By.XPATH,"(//p[text()='Jaipur Pink Panthers']/../../../..//p[@class='count'])[4]").text
points = driver.find_element(By.XPATH,"(//p[text()='Jaipur Pink Panthers']/../../../..//p[@class='count'])[5]").text
print("Matches:",matches)
print("Won:",won)
print("Lost:",lost)
print("Score:",score_diff)
print("Points:",points)
driver.quit()