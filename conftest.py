from  playwright.sync_api import Playwright, Page
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import pytest

SESSION_COOKIE = "session-username"


@pytest.fixture(scope="session", autouse=True)
def set_test_id_attribute(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).navigate() 


@pytest.fixture
def logged_in_page(page: Page, base_url: str):
    page.context.add_cookies([{"name": SESSION_COOKIE, "value": "standard_user", "url": base_url}])
    return page

@pytest.fixture
def inventory_page(logged_in_page) -> InventoryPage:
    inventory_page = InventoryPage(logged_in_page)
    return inventory_page.navigate()


