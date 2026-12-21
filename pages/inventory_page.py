from playwright.sync_api import Page

class InventoryPage:
    PATH = "/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Products", exact=True)
        self.inventory_items = page.get_by_test_id("inventory-list")
        self.inventory_item = page.get_by_test_id("inventory-item")


    def navigate(self):
        self.page.goto(self.PATH)
        return self


