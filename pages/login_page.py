class LoginPage:
    def __init__(self, page):
        self.page = page
        self.email = page.locator("#email")
        self.password = page.locator("#password")
        self.login_button = page.locator("#loginButton")
        self.result = page.locator("#result")

    def open(self, base_url: str):
        self.page.goto(base_url)

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.login_button.click()
