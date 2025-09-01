from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.common.exceptions import NoSuchElementException
import random

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://souravlayek.com/")
driver.maximize_window()
time.sleep(2)

def scroll_until_found(driver, class_name, step=400, max_scroll=5000):
    """Scroll until element with given class is found or max scroll reached"""
    scrolled = 0
    while scrolled < max_scroll:
        try:
            element = driver.find_element(By.XPATH, f"//div[contains(@class, '{class_name}')]")
            driver.execute_script("arguments[0].scrollIntoView();", element)
            return element
        except NoSuchElementException:
            driver.execute_script(f"window.scrollBy(0, {step});")
            time.sleep(0.5)
            scrolled += step
    raise Exception(f"Element with class '{class_name}' not found after scrolling {max_scroll}px")

def check_link(driver, xpath):
    try:
       
        link = WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable((By.XPATH, xpath))
        )
        href = link.get_attribute("href")
        
        link.click()
        time.sleep(2)

        WebDriverWait(driver, 5).until(lambda d: len(d.window_handles) > 1)
        driver.switch_to.window(driver.window_handles[-1])
        
        time.sleep(2)

        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        

    except Exception as e:
        print(f"Error with link {xpath}: {e}")   

def contact_form(driver, name, email, note):
    
    driver.find_element(By.LINK_TEXT, "Contact Me").click()
    time.sleep(2)

    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "note").send_keys(note)

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

container = scroll_until_found(driver, "flex flex-row justify-start gap-4 pl-4 max-w-7xl mx-auto")

images = container.find_elements(By.TAG_NAME, "img")
actions = ActionChains(driver)

for index, img in enumerate(images, start=1):
       
    driver.execute_script("arguments[0].scrollIntoView();", img)
    time.sleep(1)

    img.click()
    
    time.sleep(1)

    actions.send_keys(Keys.ESCAPE).perform()
    
    time.sleep(1)
driver.execute_script("window.scrollTo(0, 0);")


driver.find_element(By.LINK_TEXT, 'About Me').click()
time.sleep(2)

driver.find_element(By.LINK_TEXT,"Download Resume").click()
windows_opened = driver.window_handles
time.sleep(2)
driver.switch_to.window(windows_opened[1])

driver.close()
driver.switch_to.window(windows_opened[0])
time.sleep(2)

check_link(driver, "//a[contains(@href,'linkedin.com')]")
check_link(driver, "//a[normalize-space()='Read.cv']")
check_link(driver, "//a[normalize-space()='GitHub']")

driver.execute_script("window.scrollBy(0,1700);")
time.sleep(3)

driver.find_element(By.LINK_TEXT, "Let's see my works").click()
time.sleep(2)
# driver.back()

driver.find_element(By.LINK_TEXT, 'Blog').click()
driver.find_element(By.XPATH, "//input[@type='email']").send_keys("apoorva@example.com")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//div/p")))
message = driver.find_element(By.XPATH, "//div/p").text
print(message)

driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
time.sleep(2)

driver.find_element(By.LINK_TEXT, "See All").click()
time.sleep(3)

blogCards = driver.find_elements(By.CSS_SELECTOR, ".grid a")

random_card = random.choice(blogCards)
driver.execute_script("arguments[0].scrollIntoView(true);", random_card)
time.sleep(1)
driver.execute_script("arguments[0].click();", random_card)
time.sleep(3)

driver.execute_script("window.scrollTo(0, 0);")
time.sleep(2)

driver.find_element(By.LINK_TEXT, 'Works').click()
time.sleep(2)

works = driver.find_elements(By.CSS_SELECTOR, ".grid div div div img")
for work in works:
    driver.execute_script("window.scrollBy(0,1700);")
    work.click()
    time.sleep(1)
    webdriver.ActionChains(driver).send_keys(Keys.ENTER).perform()
    time.sleep(1)

driver.execute_script("window.scrollTo(0,0);")
time.sleep(2)
contact_form(driver, "James William", "jameswilliam@gmail.com", "Sending notes..")
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//div[contains(text(),'Got it')]")))
submit_msg = driver.find_element(By.XPATH, "//div[contains(text(),'Got it')]").text

