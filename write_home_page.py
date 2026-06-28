with open('pages/home_page.py', 'w', encoding='utf-8') as f:
    f.write('from selenium.webdriver.common.by import By\n')
    f.write('from pages.base_page import BasePage\n')
    f.write('import time\n')
    f.write('\n')
    f.write('\n')
    f.write('class HomePage(BasePage):\n')
    f.write('    URL = "https://www.music-center.co.il/"\n')
    f.write('\n')
    f.write('    def load(self):\n')
    f.write('        self.open(self.URL)\n')
    f.write('        time.sleep(2)\n')
    f.write('\n')
    f.write('    def accept_cookies_if_present(self):\n')
    f.write('        cookie_selectors = [\n')
    f.write('            (By.XPATH, "//button[contains(., \'\u05de\u05d0\u05e9\u05e8/\u05ea\')]"),\n')
    f.write('            (By.XPATH, "//button[contains(., \'\u05d0\u05d9\u05e9\u05d5\u05e8\')]"),\n')
    f.write('        ]\n')
    f.write('        for by, value in cookie_selectors:\n')
    f.write('            try:\n')
    f.write('                els = self.driver.find_elements(by, value)\n')
    f.write('                if els and els[0].is_displayed():\n')
    f.write('                    els[0].click()\n')
    f.write('                    time.sleep(1.5)\n')
    f.write('                    return\n')
    f.write('            except Exception:\n')
    f.write('                pass\n')
    f.write('\n')
    f.write('    def close_popups_if_present(self):\n')
    f.write('        pass\n')
    f.write('\n')
    f.write('    def go_to_bass_guitars_section(self):\n')
    f.write('        print("Navigating directly to bass page...")\n')
    f.write('        self.driver.get("https://www.music-center.co.il/89685-\u05d2\u05d9\u05d8\u05e8\u05d5\u05ea-\u05d1\u05e1")\n')
    f.write('        time.sleep(2)\n')
    f.write('        print(f"Now at: {self.driver.current_url}")\n')

print('File written successfully!')

# Verify URL is clean
with open('pages/home_page.py', 'r', encoding='utf-8') as f:
    content = f.read()

for line in content.split('\n'):
    if 'URL' in line and 'music-center' in line:
        print('URL line:', repr(line))
        break
