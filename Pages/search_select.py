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
        indexes = random.sample(range(count), 2)
        for index in indexes:
            self.cart_button.nth(index).click()
    def cart_verify(self):
        self.page.goto("https://www.giva.co/cart")
        added_items = self.page.locator("h1.body-small-adaptive").inner_text()
        print(added_items)
