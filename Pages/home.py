class HomePage:
    def __init__(self, page):
        self.page = page
    def home_navigate(self):
        self.page.goto("https://www.giva.co/")
        assert "https://web.giva.co/" in self.page.url