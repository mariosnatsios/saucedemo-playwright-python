from playwright.sync_api import expect


def test_inventory_has_six_products(inventory_page):
    expect(inventory_page.title).to_be_visible()
    expect(inventory_page.inventory_item, "Inventory should have 6 items"). to_have_count(6)
