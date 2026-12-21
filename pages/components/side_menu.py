from playwright.sync_api import Page

class SideMenu:
    def __init__(self, page: Page):
        self.page = page
        self.all_items_button = page.get_by_role("button", name="All Items")
        self.dynamic_catalog_button = page.get_by_role("button", name="Dynamic Catalog")
        self.about_link = page.get_by_role("link", name="About")
        self.logout_button = page.get_by_role("button", name="Logout")
        self.reset_app_state_button = page.get_by_role("button", name="Reset App State")
        self.close_button = page.get_by_role("button", name="Close Menu")


    def logout(self):
        from pages.login_page import LoginPage # local import to avoid circular import issue
        self.logout_button.click()
        return LoginPage(self.page)
    
    def close(self):
        self.close_button.click()
        return self


        