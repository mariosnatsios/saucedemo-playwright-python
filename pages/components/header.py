from playwright.sync_api import Page
from pages.components.side_menu import SideMenu


class HeaderComponent:
    def __init__(self, page: Page):
        self.page = page
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.cart_link = page.get_by_test_id("shopping-cart-link")

    def open_menu(self):
        self.menu_button.click()
        return SideMenu(self.page)
        