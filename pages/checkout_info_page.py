from playwright.sync_api import Page
from pages.checkout_overview_page import CheckoutOverviewPage

class CheckoutInformationPage():
    PATH = "/checkout-step-one.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Checkout: Your Information")
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.postal_code_input = page.get_by_placeholder("Postal Code")
        self.cancel_button = page.get_by_role('button', name='Cancel')
        self.continue_button = page.get_by_role('button', name='Continue')
        self.error_message = page.get_by_role("alert")

    def navigate(self):
        self.page.goto(self.PATH)
        return self

    def cancel_checkout_info(self):
        from pages.cart_page import CartPage
        self.cancel_button.click()
        return CartPage(self.page)
    
    def fill_checkout_information(self, firstname, lastname, zipcode):
        self.first_name_input.fill(firstname)
        self.last_name_input.fill(lastname)
        self.postal_code_input.fill(zipcode)
        return self

    def submit_checkout_information(self, firstname, lastname, zipcode):
        checkout_info_page = self.fill_checkout_information(firstname, lastname, zipcode)
        checkout_info_page.continue_button.click()
        return CheckoutOverviewPage(self.page)
    
    def submit_checkout_information_fail(self, firstname, lastname, zipcode):
        checkout_info_page = self.fill_checkout_information(firstname, lastname, zipcode)
        checkout_info_page.continue_button.click()
        return self
