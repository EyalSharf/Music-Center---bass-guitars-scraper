import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.home_page import HomePage
from pages.bass_page import BassPage
from utils.excel_exporter import export_to_excel


def create_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--lang=he-IL")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(2)
    return driver


def main():
    driver = create_driver()

    try:
        # ── Step 1: Load homepage and dismiss any overlays ─────────────────
        home = HomePage(driver)
        print("Loading homepage...")
        home.load()
        home.accept_cookies_if_present()
        home.close_popups_if_present()

        # ── Step 2: Navigate via the real hover menu ────────────────────────
        print("Navigating to Bass Guitars via menu...")
        home.go_to_bass_guitars_section()

        # Confirm we landed on the right page
        print(f"Current URL: {driver.current_url}")
        if "בס" not in driver.current_url and "89685" not in driver.current_url:
            print("WARNING: URL doesn't look like the bass page — check navigation.")

        # ── Step 3: Scrape ──────────────────────────────────────────────────
        bass = BassPage(driver)
        print("\nStarting scrape...")
        items = bass.scrape_all_pages()

        # ── Step 4: Export ──────────────────────────────────────────────────
        if not items:
            print("\nNo items found. Check selectors in bass_page.py.")
        else:
            print(f"\nDone! {len(items)} items collected.")
            for item in items[:5]:
                print(f"  {item['model']} — {item['price']}")
            export_to_excel(items, "bass_guitars.xlsx")

    except Exception as e:
        print(f"\nScript failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
