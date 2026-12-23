from playwright.sync_api import Page
from pages.checkout_info_page import CheckoutInformationPage


class CartPage():

    PATH = "/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.cart_list = page.get_by_test_id("cart-list")
        self.cart_item = page.get_by_test_id("inventory-item")
        self.cart_item_names = page.get_by_test_id("inventory-item-name")
        self.cart_item_prices = page.get_by_test_id("inventory-item-price")
        self.continue_shopping_button = page.get_by_role('button', name= "Continue Shopping")
        self.checkout_button = page.get_by_role('button', name= "Checkout")
        self.title = page.get_by_text("Your Cart", exact=True)

    def continue_shopping(self):
        from pages.inventory_page import InventoryPage
        self.continue_shopping_button.click()
        return InventoryPage(self.page)


    def checkout(self):
        self.checkout_button.click()
        return CheckoutInformationPage(self.page)


