from playwright.sync_api import expect
from pages.login_page import LoginPage
import pytest
import config
from utils import parse_product_price

@pytest.mark.smoke
def test_complete_purchase(login_page: LoginPage):
    """FULL FLOW"""

    # Perform Login Step
    inventory_page = login_page.login(config.SAUCE_USERNAME, config.SAUCE_PASSWORD)
    # Check inventory products are loaded
    expect(inventory_page.inventory_items).to_have_count(6)

    # Apply price sorting: Lower to Higher
    expected_price_order = sorted(inventory_page.item_prices.all_inner_texts(), key=parse_product_price)
    inventory_page.product_sort("Price (low to high)")
    expect(inventory_page.active_sort_option, "Wrong sort option is selected").to_have_text("Price (low to high)")
    expect(inventory_page.item_prices, "Porducts seem to be not sorted by price!").to_have_text(expected_price_order)

    # Add the two cheapeast products to cart
    two_cheapest = inventory_page.item_names.all_inner_texts()[:2]
    inventory_page.add_products_to_cart(two_cheapest)
    expect(inventory_page.header.cart_badge, "Cart badge should show 2").to_have_text("2")

    # Go to Cart page
    cart_page = inventory_page.header.open_cart()
    expect(cart_page.cart_item_names, "Wrong products in cart").to_have_text(two_cheapest)

    # Go to Checkout information page
    checkout_info_page = cart_page.checkout()
    expect(checkout_info_page.title, "Checkout form not visible!").to_be_visible()

    # Fill the checkout form and submit it
    checkout_overview_page = checkout_info_page.submit_checkout_information("John", "Rambo", "666")
    expect(checkout_overview_page.title, "Checkot overview was not loaded ").to_be_visible()

    # Check the Item total cost
    expected_item_total = parse_product_price(checkout_overview_page.item_prices.nth(0).inner_text()) + parse_product_price(checkout_overview_page.item_prices.nth(1).inner_text())
    expect(checkout_overview_page.item_total).to_have_text(f"Item total: ${expected_item_total}")

    # Hit Finish and assert Thank you message
    checkout_complete_page = checkout_overview_page.finish_checkout()
    expect(checkout_complete_page.thanks_message).to_be_visible()
