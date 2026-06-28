from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class BassPage(BasePage):

    def _scroll_to_load_all(self):
        print("Scrolling page to load all products...")
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        while True:
            for _ in range(20):
                self.driver.execute_script("window.scrollBy(0, 600);")
                time.sleep(0.15)
            time.sleep(1.5)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)
        print("Scroll complete.")

    def _extract_products_on_current_page(self):
        products = []

        try:
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[id^='item_id_']"))
            )
        except Exception:
            print("  Warning: product cards did not appear.")
            return products

        cards = self.driver.find_elements(By.CSS_SELECTOR, "div[id^='item_id_']")
        print(f"  Found {len(cards)} product cards on this page.")

        for card in cards:
            model = "N/A"
            price = "N/A"

            # ── Model name: h3.title.text-center inside div.wrap ──────────────
            try:
                title_el = card.find_element(By.CSS_SELECTOR, "div.wrap h3.title.text-center")
                text = title_el.text.strip()
                if text:
                    model = text
            except Exception:
                pass

            # Fallback: the wrapping anchor's href slug (last path segment)
            if model == "N/A":
                try:
                    link = card.find_element(By.CSS_SELECTOR, "div.wrap a[href*='/items/']")
                    href = link.get_attribute("href") or ""
                    slug = href.rstrip("/").split("/")[-1]
                    if slug:
                        model = slug
                except Exception:
                    pass

            # ── Price ─────────────────────────────────────────────────────────
            try:
                price_selectors = [
                    "p[class*='center-price-in-grid']",
                    "p[class*='center_price']",
                    ".price",
                    "[class*='price']",
                ]
                for sel in price_selectors:
                    price_els = card.find_elements(By.CSS_SELECTOR, sel)
                    for pel in price_els:
                        raw = pel.text.strip()
                        if raw and any(c.isdigit() for c in raw):
                            price = raw.replace("₪", "").replace("שקל", "").replace("ש״ח", "").strip()
                            break
                    if price != "N/A":
                        break
            except Exception:
                pass

            if model != "N/A":
                products.append({"model": model, "price": price})

        return products

    def scrape_all_pages(self):
        all_products = []
        page_num = 1

        while True:
            print(f"\n── Page {page_num} ──")
            self._scroll_to_load_all()
            page_products = self._extract_products_on_current_page()
            all_products.extend(page_products)
            print(f"  Collected so far: {len(all_products)} items total.")

            # Check for next page button
            try:
                next_btns = self.driver.find_elements(
                    By.CSS_SELECTOR, "a.next, a[rel='next'], li.next > a"
                )
                active = [b for b in next_btns if b.is_displayed() and b.is_enabled()]
                if active:
                    active[0].click()
                    print("  Going to next page...")
                    time.sleep(2)
                    page_num += 1
                else:
                    print("  Last page reached.")
                    break
            except Exception:
                print("  No next page found. Done.")
                break

        return all_products
