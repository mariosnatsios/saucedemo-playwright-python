from playwright.sync_api import Page


class CheckoutCompletePage():
    PATH = "/checkout-complete.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Checkout! Complete!")
        self.thanks_message = page.get_by_role('heading', name= "Thank you for your order!")
        self.back_home_buttom = page.get_by_role('button', name="Back Home")


    def get_back_home(self):
        from pages.inventory_page import InventoryPage
        self.back_home_buttom.click()
        return InventoryPage(self.page)