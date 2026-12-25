from playwright.sync_api import expect
from pages.login_page import LoginPage
import pytest
import config

#---------------------------- HAPPY -----------------------------------
@pytest.mark.smoke
def test_login_standard_user(login_page: LoginPage, base_url: str):
    inventory = login_page.login(config.SAUCE_USERNAME, config.SAUCE_PASSWORD)
    expect(inventory.page, "Login should lead to the inventory page").to_have_url(f"{base_url}{inventory.PATH}")
    expect(inventory.title, "Inventory title should be visible after login").to_be_visible()

#------------------------------ NEGATIVE -------------------------------
login_data = [
    ("", "", "Epic sadface: Username is required"),
    ("username", "", "Epic sadface: Password is required"),
    ("username", "password", "Epic sadface: Username and password do not match any user in this service"),
    ("locked_out_user", config.SAUCE_PASSWORD, "Epic sadface: Sorry, this user has been locked out.")

]

@pytest.mark.parametrize("username, password, error_message", login_data, ids=["empty_username", "empty_password", "wrong_password", "locked_out"],)
def test_login_failures(login_page: LoginPage, username, password, error_message):
    # Fill login form and submit
    login_page.login_fail(username, password)
    # Assert error message
    expect(login_page.error_message, "Login error message is wrong or missing").to_have_text(error_message)


def test_login_error_can_be_dismissed(login_page: LoginPage):
    login_page.login_fail("", "")
    # Error must exist before we dismiss it
    expect(login_page.error_message, "Error should appear after a failed login").to_be_visible()
    # Press the x button and dismiss the error
    login_page.dismiss_error()
    # Assert error message is now hidden
    expect(login_page.error_message, "Error should disappear after dismissing it").to_be_hidden()