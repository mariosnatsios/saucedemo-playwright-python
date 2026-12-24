from  playwright.sync_api import Playwright, Page
from pages.inventory_page import InventoryPage
from pages.checkout_info_page import CheckoutInformationPage
from pages.login_page import LoginPage
import pytest
import config

SESSION_COOKIE = "session-username"


@pytest.fixture(scope="session", autouse=True)
def set_test_id_attribute(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).navigate() 


@pytest.fixture
def logged_in_page(page: Page, base_url: str):
    page.context.add_cookies([{"name": SESSION_COOKIE, "value": config.SAUCE_USERNAME, "url": base_url}])
    return page

@pytest.fixture
def inventory_page(logged_in_page) -> InventoryPage:
    inventory_page = InventoryPage(logged_in_page)
    return inventory_page.navigate()

@pytest.fixture
def checkout_info_page(logged_in_page) -> CheckoutInformationPage:
    checkout_info_page = CheckoutInformationPage(logged_in_page)
    return checkout_info_page.navigate()


