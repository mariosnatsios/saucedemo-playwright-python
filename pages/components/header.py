from playwright.sync_api import Page
from pages.components.side_menu import SideMenu
from pages.cart_page import CartPage


class HeaderComponent:
    def __init__(self, page: Page):
        self.page = page
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.shopping_cart_link = page.get_by_test_id("shopping-cart-link")

    def open_menu(self):
        self.menu_button.click()
        return SideMenu(self.page)
    
    def open_cart(self):
        self.shopping_cart_link.click()
        return CartPage(self.page)
        