from selenium import webdriver  # type: ignore[import-not-found]
from selenium.webdriver.common.by import By
import time

def test_valid_login():
    # Step 1: Open Chrome browser
    driver = webdriver.Chrome()

    # Step 2: Open demo login website
    driver.get("https://practicetestautomation.com/practice-test-login/")

    # Step 3: Enter valid username
    driver.find_element(By.ID, "username").send_keys("student")

    # Step 4: Enter valid password
    driver.find_element(By.ID, "password").send_keys("Password123")

    # Step 5: Click Submit button
    driver.find_element(By.ID, "submit").click()

    # Wait for a few seconds to see result
    
    driver.find_element(By.ID, "logout").click()
    time.sleep(5)

    # Close browser
    driver.quit()


# Run the test
test_valid_login()