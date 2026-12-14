from playwright.sync_api import Page


class Login:
    def __init__(self,page:Page):
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.loginbutton =page.locator("#login-button")



    def enter_username(self,username):
        self.username.fill(username)

    def enter_password(self,password):
        self.password.fill(password)

    def login_button(self):
        self.loginbutton.click()
        