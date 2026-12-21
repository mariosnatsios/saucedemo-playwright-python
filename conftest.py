from  playwright.sync_api import Playwright, Page
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import pytest


@pytest.fixture(scope="session", autouse=True)
def set_test_id_attribute(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page):
    return LoginPage(page).navigate() 


@pytest.fixture
def inventory_page(page: Page):
    inventory_page = LoginPage(page).login("standard_user", "secret_sauce")
    return inventory_page

    
