from playwright.sync_api import Page

class Menubar:
    def __init__(self,page:Page):
        self.dyanmiccatalog = page.locator("#dynamic_catalog_sidebar_link")
        self.slider = page.locator("#dynamic_catalog_slider_link")
        self.spinner = page.locator("#dynamic_catalog_spinner_link")
        self.menubar = page.locator("#react-burger-menu-btn")
        self.logout = page.locator("#logout_sidebar_link")


    def click_menubar(self):
        self.menubar.click()

    def click_logout(self):
        self.logout.click()

    def click_dyanmiccatalog(self):
        self.dyanmiccatalog.click()

    def click_slider(self):
        self.slider.click()

    def click_spinner(self):
        self.spinner.click()