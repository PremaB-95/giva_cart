from Pages.login import Login

def test_login(page):
    login = Login(page)
    login.enter_number("9038589048")
    login.handle_otp()