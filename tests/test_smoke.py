from playwright.sync_api import Page, expect
import pytest

@pytest.mark.smoke
def test_saucedemo_opens(page: Page):
    page.goto("https://www.saucedemo.com")
    expect(page.get_by_text("Swag Labs")).to_be_visible()

