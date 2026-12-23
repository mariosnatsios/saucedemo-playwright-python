from playwright.sync_api import Page
from pages.checkout_complete_page import CheckoutCompletePage

class CheckoutOverviewPage():
    
    PATH = "/checkout-step-two.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Checkout: Overview", exact=True)
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.item_total = page.get_by_test_id("subtotal-label")
        self.finish_button = page.get_by_role("button", name="Finish")
        self.cancel_button = page.get_by_role("button", name="Cancel")


    def cancel_checkout_overview(self):
        from pages.inventory_page import InventoryPage
        self.cancel_button.click()
        return InventoryPage(self.page)
        
    def finish_checkout(self):
        from pages.checkout_info_page import CheckoutInformationPage
        self.finish_button.click()
        return CheckoutCompletePage(self.page)


