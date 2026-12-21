from playwright.sync_api import Page
from pages.components.product_card import ProductCard

class InventoryPage:
    PATH = "/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Products", exact=True)
        self.inventory_items = page.get_by_test_id("inventory-item")


    def navigate(self):
        self.page.goto(self.PATH)
        return self
    
    def product_card(self, name: str):
        root_locator = self.inventory_items.filter(has=self.page.get_by_text(name, exact=True))
        product_card = ProductCard(root_locator)
        return product_card



