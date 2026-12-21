from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import pytest

@pytest.mark.smoke
def test_logout_lands_to_login_page(inventory_page):
    login_page = inventory_page.header.open_menu().logout()
    expect(login_page.login_button, "Afrer logout the user is redirected to login page").to_be_visible()
    


def test_inventory_not_accessible_after_logout(inventory_page, base_url):
    # Logout
    login_page = inventory_page.header.open_menu().logout()
    # Navigate by url to Inventory page
    inventory_page.navigate()
    # Assert the error message visible in login form
    expect(login_page.error_message, "Error message should be visible").to_have_text("Epic sadface: You can only access '/inventory.html' when you are logged in.")
    # Assert tha the page url is still the one of login page
    expect(login_page.page, "After logout we should remain to login page").to_have_url(f"{base_url}{login_page.PATH}")


def test_close_menu_hides_it(inventory_page):
    # Open the menu and assert the visibility of at least one option
    side_menu = inventory_page.header.open_menu()
    expect(side_menu.logout_button, "With an opened menu the Logout option should be visible").to_be_visible()
    # Close the menu
    side_menu.close()
    # Assert menu is now hidden
    expect(side_menu.logout_button, "Menu should become hidden after clicking the Close Menu button").to_be_hidden()


