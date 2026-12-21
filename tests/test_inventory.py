from playwright.sync_api import expect
import pytest

PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Onesie",
]


def test_inventory_has_six_products(inventory_page):
    expect(inventory_page.title).to_be_visible()
    expect(inventory_page.inventory_items, "Inventory should have 6 items"). to_have_count(6)

@pytest.mark.parametrize("product", PRODUCTS)
def test_add_to_cart_enables_remove_button(inventory_page, product):
    product_card = inventory_page.product_card(product).add_to_cart()

    expect(product_card.remove_button, f"Remove button should me visible after adding '{product}' to cart").to_be_visible()
    expect(product_card.add_button, f"Add to card button should me hidden after adding '{product}' to cart").to_be_hidden()


def test_add_to_cart_updates_badge(inventory_page):
    # Empty cart at the beginning
    cart_badge = inventory_page.header.cart_badge
    expect(cart_badge, "Empty cart at the beginning so cart badge should be hidden").to_be_hidden()
    # Add 2 products
    inventory_page.add_products_to_cart(PRODUCTS[:2])
    expect(cart_badge, "Cart badge value should be 2 after adding exactly 2 products to cart").to_have_text("2")


