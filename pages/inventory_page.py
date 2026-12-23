from playwright.sync_api import Page
from pages.components.product_card import ProductCard
from pages.components.header import HeaderComponent

class InventoryPage:
    PATH = "/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Products", exact=True)
        self.inventory_items = page.get_by_test_id("inventory-item")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.header = HeaderComponent(page)
        self.sort_dropdown = page.get_by_test_id("product-sort-container")
        self.active_sort_option = page.get_by_test_id("active-option")

    def navigate(self):
        self.page.goto(self.PATH)
        return self
    
    def product_card(self, name: str):
        root_locator = self.inventory_items.filter(has=self.page.get_by_text(name, exact=True))
        product_card = ProductCard(root_locator)
        return product_card
    
    def add_products_to_cart(self, product_names):
        for product_name in product_names:
            card = self.product_card(product_name)
            card.add_to_cart()
        return self
    
    def product_sort(self, option: str):
        self.sort_dropdown.select_option(label=option)
        return self
    




