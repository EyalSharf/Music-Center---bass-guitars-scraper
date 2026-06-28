from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    def open(self, url):
        self.driver.get(url)
    def safe_click_first_matching(self, selector_list):
        for by, value in selector_list:
            try:
                elements = self.driver.find_elements(by, value)
                if elements:
                    elements[0].click()
                    return True
            except Exception:
                pass
        return False