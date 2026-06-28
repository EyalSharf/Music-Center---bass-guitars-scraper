from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class HomePage(BasePage):
    URL = "https://www.music-center.co.il/"

    def load(self):
        self.open(self.URL)
        time.sleep(2)

    def accept_cookies_if_present(self):
        cookie_selectors = [
            (By.XPATH, "//button[contains(., 'מאשר/ת')]"),
            (By.XPATH, "//button[contains(., 'אישור')]"),
        ]
        for by, value in cookie_selectors:
            try:
                els = self.driver.find_elements(by, value)
                if els and els[0].is_displayed():
                    els[0].click()
                    time.sleep(1.5)
                    return
            except Exception:
                pass

    def close_popups_if_present(self):
        pass

    def go_to_bass_guitars_section(self):
        print("Navigating directly to bass page...")
        self.driver.get("https://www.music-center.co.il/89685-גיטרות-בס")
        time.sleep(2)
        print(f"Now at: {self.driver.current_url}")
