from Pages.login import Login

def test_login(page):
    login = Login(page)
    login.enter_number("8240493663")
    login.handle_otp()

def test_invalid_login(page):
    login = Login(page)
    login.enter_number("8240493663")
    login.handle_otp()
