from playwright.sync_api import expect
from pages.login_page import LoginPage
import pytest
import config

@pytest.mark.smoke
def test_login_standard_user(login_page: LoginPage, base_url: str):
    inventory = login_page.login(config.SAUCE_USERNAME, config.SAUCE_PASSWORD)
    expect(inventory.page).to_have_url(f"{base_url}{inventory.PATH}")
    expect(inventory.title).to_be_visible()
