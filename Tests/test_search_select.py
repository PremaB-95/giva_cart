from Pages.search_select import SearchSelect

def test_search_select(page):
    search_select = SearchSelect(page)
    search_select.search("Ring")
    search_select.select()
    search_select.cart_verify()
    search_select.verify_amount()

