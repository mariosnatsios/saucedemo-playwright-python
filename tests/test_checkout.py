from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.checkout_info_page import CheckoutInformationPage
import pytest
import config
from utils import parse_product_price


# ----------------------------- HAPPY --------------------------------------------
@pytest.mark.smoke
def test_complete_purchase(login_page: LoginPage):
    """FULL FLOW"""

    # Perform Login Step
    inventory_page = login_page.login(config.SAUCE_USERNAME, config.SAUCE_PASSWORD)
    # Check inventory products are loaded
    expect(inventory_page.inventory_items, "Inventory products were not loaded!").to_have_count(6)

    # Apply price sorting: Lower to Higher
    expected_price_order = sorted(inventory_page.item_prices.all_inner_texts(), key=parse_product_price)
    inventory_page.product_sort("Price (low to high)")
    expect(inventory_page.active_sort_option, "Wrong sort option is selected").to_have_text("Price (low to high)")
    expect(inventory_page.item_prices, "Porducts seem to be not sorted by price!").to_have_text(expected_price_order)

    # Add the two cheapeast products to cart
    two_cheapest_names = inventory_page.item_names.all_inner_texts()[:2]
    two_cheapest_prices = inventory_page.item_prices.all_inner_texts()[:2]
    inventory_page.add_products_to_cart(two_cheapest_names)
    expect(inventory_page.header.cart_badge, "Cart badge should show 2").to_have_text("2")

    # Go to Cart page and check that it contains the initially selected products
    cart_page = inventory_page.header.open_cart()
    expect(cart_page.cart_item_names, "Wrong products in cart").to_have_text(two_cheapest_names)
    expect(cart_page.cart_item_prices, "Wrong product prices in cart").to_have_text(two_cheapest_prices)

    # Go to Checkout information page
    checkout_info_page = cart_page.checkout()
    expect(checkout_info_page.title, "Checkout form not visible!").to_be_visible()

    # Fill the checkout form and submit it
    checkout_overview_page = checkout_info_page.submit_checkout_information("John", "Rambo", "666")
    expect(checkout_overview_page.title, "Checkout overview was not loaded ").to_be_visible()

    # Check the Item total cost using the inital prices from the inventory page
    expected_item_total = parse_product_price(two_cheapest_prices[0]) + parse_product_price(two_cheapest_prices[1])
    expect(checkout_overview_page.item_total, "Item total should equal the sum of the 2 cheapest inventory products").to_have_text(f"Item total: ${expected_item_total}")

    # Hit Finish and assert Thank you message
    checkout_complete_page = checkout_overview_page.finish_checkout()
    expect(checkout_complete_page.thanks_message, "Confirmation message is wrong or missing!").to_be_visible()

# ---------------------------- NEGATIVE ----------------------------------------------------------------

checkout_data = [
    ("", "", "", "Error: First Name is required"),
    ("", "last", "123", "Error: First Name is required" ),
    ("first", "", "123", "Error: Last Name is required"),
    ("first", "last", "", "Error: Postal Code is required"),
]

@pytest.mark.parametrize("firstname, lastname, zipcode, error_message", checkout_data, ids = ["empty_all","empty_firstname", "empty_lastname", "empty_zipcode"])
def test_checkout_fails(checkout_info_page: CheckoutInformationPage, firstname, lastname, zipcode, error_message):
    # Fill checkout information form and submit
    checkout_info_page.submit_checkout_information_fail(firstname, lastname, zipcode)
    # Asser error message
    expect(checkout_info_page.error_message, "Checkout should fail with the correct error message").to_have_text(error_message)
