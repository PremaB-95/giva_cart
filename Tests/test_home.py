from Pages.home import HomePage

def test_home(page):
    home = HomePage(page)
    home.home_navigate()

