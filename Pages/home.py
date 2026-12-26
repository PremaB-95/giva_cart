import re
from playwright.sync_api import expect

class HomePage:
    def __init__(self, page):
        self.page = page
    def home_navigate(self):
        self.page.goto("https://www.giva.co/", wait_until="domcontentloaded")
        expect(self.page).to_have_url(re.compile(r"^https://web\.giva\.co/"))
