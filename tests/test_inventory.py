from playwright.sync_api import expect
from utils import parse_product_price
import pytest

PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Onesie",
]


def test_inventory_has_six_products(inventory_page):
    expect(inventory_page.title, "Inventory title should be visible").to_be_visible()
    expect(inventory_page.inventory_items, "Inventory should have 6 items").to_have_count(6)

@pytest.mark.parametrize("product", PRODUCTS)
def test_add_to_cart_enables_remove_button(inventory_page, product):
    product_card = inventory_page.product_card(product).add_to_cart()

    expect(product_card.remove_button, f"Remove button should be visible after adding '{product}' to cart").to_be_visible()
    expect(product_card.add_button, f"Add to cart button should be hidden after adding '{product}' to cart").to_be_hidden()


def test_add_to_cart_updates_badge(inventory_page):
    # Empty cart at the beginning
    cart_badge = inventory_page.header.cart_badge
    expect(cart_badge, "Empty cart at the beginning so cart badge should be hidden").to_be_hidden()
    # Add 2 products
    inventory_page.add_products_to_cart(PRODUCTS[:2])
    expect(cart_badge, "Cart badge value should be 2 after adding exactly 2 products to cart").to_have_text("2")

def test_remove_from_cart_clears_badge(inventory_page):
    cart_badge = inventory_page.header.cart_badge
    # Badge must exist before we remove the product
    product_card = inventory_page.product_card(PRODUCTS[0]).add_to_cart()
    expect(cart_badge, "Cart badge should be 1 after adding a product").to_have_text("1")
    # Remove the product
    product_card.remove_from_cart()
    expect(cart_badge, "Cart badge should be hidden after removing the only product").to_be_hidden()
    expect(product_card.add_button, "Add to cart button should be visible again after removing the product").to_be_visible()


def test_sort_by_price_low_to_high(inventory_page):

    # Assert that 6 inventory products are loaded
    expect(inventory_page.inventory_items, "Inventory should have 6 products").to_have_count(6)
    # Get the initial price order and create the final/expected one
    initial_order = inventory_page.item_prices.all_inner_texts()
    expected_order = sorted(initial_order, key=parse_product_price)
    # Select the sorting filter/optiion
    inventory_page.product_sort("Price (low to high)")
    expect(inventory_page.active_sort_option, "Wrong sort option is selected").to_have_text("Price (low to high)")
    # Assert the price list is the same with the expected one after the sorting
    expect(inventory_page.item_prices, "Products are not sorted by price!").to_have_text(expected_order)