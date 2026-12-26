import random
class SearchSelect:
    def __init__(self, page):
        self.page = page
        self.search_box= page.locator("//input[@id='Search-In-Modal']").nth(0)
        self.cart_button= page.get_by_role("button", name="Add to Cart")
    def search(self, keyword):
        self.page.goto("https://www.giva.co/")
        self.search_box.fill(keyword)
        self.search_box.press("Enter")

        self.page.wait_for_load_state("domcontentloaded")

    def select(self):
        self.cart_button = self.page.get_by_role(
            "button", name="Add to Cart"
        )

        self.cart_button.first.wait_for(state="visible")
        count = self.cart_button.count()
        # Added buttons turn into "View Cart", so click from the highest index down to keep the rest in place
        indexes = sorted(random.sample(range(count), 2), reverse=True)
        for index in indexes:
            with self.page.expect_response(
                lambda r: "/api/store-front/cart" in r.url and r.request.method == "POST"
            ):
                self.cart_button.nth(index).click()
    def cart_verify(self):
        self.page.goto("https://www.giva.co/cart")
        items = self.page.locator("h1.body-small-adaptive")
        items.first.wait_for(state="visible")
        added_items = items.all_inner_texts()
        print(added_items)
        assert len(added_items) == 2, f"Expected 2 items in cart, found {len(added_items)}: {added_items}"
