from playwright.sync_api import Page
from pages.inventory_page import InventoryPage

class LoginPage:
    PATH = "/"
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.get_by_role("alert")
        self.dismiss_error_button = page.get_by_role("button", name="Dismiss error")

    def navigate(self):
        self.page.goto(self.PATH)
        return self
    
    def submit_login_credentials(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()


    def login(self, username, password):
        self.submit_login_credentials(username, password)
        return InventoryPage(self.page)


    def login_fail(self, username, password):
        self.submit_login_credentials(username, password)
        return self

    def dismiss_error(self):
        self.dismiss_error_button.click()
        return self