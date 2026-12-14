from playwright.sync_api import Page

class CheckoutDetails:
    def __init__(self,page:Page):
        self.firstname = page.locator("#first-name")
        self.lastname = page.locator("#last-name")
        self.postalcode = page.locator("#postal-code")
        self.continuebutton = page.locator("#continue")
        self.cancelbutton = page.locator("#cancel")

    def enter_firstname(self,firstname):
        self.firstname.fill(firstname)

    def enter_lastname(self,lastname):
        self.lastname.fill(lastname)

    def enter_postalcode(self,postalcode):
        self.postalcode.fill(postalcode)

    def click_continue(self):
        self.continuebutton.click()

    def click_cancel(self):
        self.cancelbutton.click()

