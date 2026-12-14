from playwright.sync_api import Page

class DetailsOverview:
    def __init__(self,page:Page):
        self.overview = page.locator("#checkout_summary_container")
        self.finishbutton = page.locator("#finish")
        self.cancelbutton = page.locator("#cancel")

    def click_overview(self):
        self.overview.click()

    def click_finish(self):
        self.finishbutton.click()

    def click_cancel(self):
        self.cancelbutton.click()
