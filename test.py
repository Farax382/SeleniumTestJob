from selenium import webdriver
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open Wikipedia
driver.get("https://www.wikipedia.org")

# Verify title
if "Wikipedia" in driver.title:
    print("Title Verified Successfully")
else:
    print("Title Verification Failed")

# Wait 3 seconds
time.sleep(3)

# Close browser
driver.quit()