import os

h = "https"
d = "www.music-center.co.il"
home = h + "://" + d + "/"
bass = h + "://" + d + "/89685-" + "\u05d2\u05d9\u05d8\u05e8\u05d5\u05ea" + "-" + "\u05d1\u05e1"
c1 = "\u05de\u05d0\u05e9\u05e8/\u05ea"
c2 = "\u05d0\u05d9\u05e9\u05d5\u05e8"

lines = []
lines.append("from selenium.webdriver.common.by import By\n")
lines.append("from pages.base_page import BasePage\n")
lines.append("import time\n\n\n")
lines.append("class HomePage(BasePage):\n")
lines.append("    URL = " + repr(home) + "\n\n")
lines.append("    def load(self):\n")
lines.append("        self.open(self.URL)\n")
lines.append("        time.sleep(2)\n\n")
lines.append("    def accept_cookies_if_present(self):\n")
lines.append("        for by, value in [\n")
lines.append("            (By.XPATH, \"//button[contains(., '\" + c1 + \"')]\"),\n")
lines.append("            (By.XPATH, \"//button[contains(., '\" + c2 + \"')]\"),\n")
lines.append("        ]:\n")
lines.append("            try:\n")
lines.append("                els = self.driver.find_elements(by, value)\n")
lines.append("                if els and els[0].is_displayed():\n")
lines.append("                    els[0].click()\n")
lines.append("                    time.sleep(1.5)\n")
lines.append("                    return\n")
lines.append("            except Exception:\n")
lines.append("                pass\n\n")
lines.append("    def close_popups_if_present(self):\n")
lines.append("        pass\n\n")
lines.append("    def go_to_bass_guitars_section(self):\n")
lines.append("        print('Navigating directly to bass page...')\n")
lines.append("        self.driver.get(" + repr(bass) + ")\n")
lines.append("        time.sleep(2)\n")
lines.append("        print(f'Now at: {self.driver.current_url}')\n")

os.makedirs("pages", exist_ok=True)
with open("pages/home_page.py", "w", encoding="utf-8") as f:
    f.writelines(lines)

print("Done!")
from pages.home_page import HomePage
print("URL =", repr(HomePage.URL))
import os
