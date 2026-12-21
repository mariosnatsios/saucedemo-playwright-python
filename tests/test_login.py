from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest

@pytest.mark.smoke
def test_login_standard_user(login_page: LoginPage, base_url: str):
    inventory = login_page.login("standard_user", "secret_sauce")
    expect(inventory.page).to_have_url(f"{base_url}{inventory.PATH}")
    expect(inventory.title).to_be_visible()
