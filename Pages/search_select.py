import random
import re
from playwright.sync_api import expect
import time

class SearchSelect:
    def __init__(self, page):
        self.page = page
        self.search_box= page.locator("//input[@id='Search-In-Modal']").nth(0)
        self.cart_button= page.get_by_role("button", name="Add to Cart")
    def search(self, keyword):
        self.page.goto("https://www.giva.co/", wait_until="domcontentloaded")
        self.search_box.fill(keyword)
        self.search_box.press("Enter")

        self.page.wait_for_url(re.compile(r"/search\?q="), wait_until="domcontentloaded")

    def select(self):
        self.cart_button = self.page.get_by_role(
            "button", name="Add to Cart"
        )

        # Products render progressively, so wait until at least two can be picked
        expect(self.cart_button.nth(1)).to_be_visible()
        # Buttons render before their click handlers are attached; clicks are ignored until the page has loaded
        self.page.wait_for_load_state("load")
        count = self.cart_button.count()
        # Added buttons turn into "View Cart", so click from the highest index down to keep the rest in place
        indexes = sorted(random.sample(range(count), 2), reverse=True)
        for index in indexes:
            with self.page.expect_response(
                lambda r: "/api/store-front/cart" in r.url and r.request.method == "POST"
            ):
                self.cart_button.nth(index).click()
    def cart_verify(self):
        self.page.goto("https://www.giva.co/cart", wait_until="domcontentloaded")
        items = self.page.locator("h1.body-small-adaptive")
        expect(items).to_have_count(2)
        time.sleep(30)
        added_items = items.all_inner_texts()
        print(added_items)
    def verify_amount(self):
        item_prices= self.page.locator("//span[@class='font-semibold md:text-lg']").all_inner_texts()
        amounts = [
            float(re.sub(r"[^\d.]", "", price))
            for price in item_prices
        ]
        total_amount = sum(amounts)
        coupon_discount = self.page.locator(
            "//div[contains(@class,'justify-between')][.//span[text()='Coupon Applied']]//span[contains(@class,'text-[#1BAB80]')]"
        ).inner_text()

        coupon_discount = float(re.sub(r"[^\d.]", "", coupon_discount))

        est_total1= self.page.locator("//span[@class='flex items-center gap-1 justify-end']").inner_text()
        est_total = float(re.sub(r"[^\d.]", "", est_total1))
        actual_total= total_amount - coupon_discount
        assert actual_total == est_total