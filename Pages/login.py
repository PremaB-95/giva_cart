from playwright.sync_api import sync_playwright, expect

class Login:
    def __init__(self, page):
        self.page = page
        self.number = page.get_by_placeholder("Enter 10 digit phone number")
        self.request_button = page.get_by_role("button", name="Request OTP")
    def enter_number(self, phone_number):
        self.page.goto("https://www.giva.co/login")
        self.number.fill(phone_number)
        self.request_button.click()
    def handle_otp(self):
        otp = input("Enter the OTP: ")
        self.page.locator("//input[@autocomplete='one-time-code']").fill(otp)
        self.page.locator("//button[text()='Verify']").click()
        self.page.locator("//div[@id='icon-account']").click()
        expect(self.page).to_have_url("https://www.giva.co/user/personal-info")
    def handle_invalid_otp(self):
        otp = input("Enter the OTP: ")
        self.page.locator("//input[@autocomplete='one-time-code']").fill(otp)
        self.page.locator("//button[text()='Verify']").click()
        expect(self.page.locator("//p[@id='otp-error']")).to_have_text("Incorrect OTP, please try again")