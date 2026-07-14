from selenium import webdriver  # type: ignore[import-not-found]
from selenium.webdriver.common.by import By
import time




def test_invalid_login():
    # Step 1: Open Chrome browser
    driver = webdriver.Chrome()

    # Step 2: Open demo login website
    driver.get("https://practicetestautomation.com/practice-test-login/")

    # Step 3: Enter invalid username
    driver.find_element(By.ID, "username").send_keys("invalidUser")

    # Step 4: Enter invalid password
    driver.find_element(By.ID, "password").send_keys("invalidPassword")

    # Step 5: Click Submit button
    driver.find_element(By.ID, "submit").click()
    
    time.sleep(2)

    # Verify error message
    error_element = driver.find_element(By.ID, "error")
    assert error_element.is_displayed(), "Error message is not displayed"
    assert "invalid" in error_element.text.lower(), f"Unexpected error message: {error_element.text}"
    print("Invalid login test passed!")

    # Close browser
    driver.quit()


# Run the tests
test_valid_login()
test_invalid_login()