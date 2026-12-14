from playwright.sync_api import Page

class CartDetail:
    def __init__(self,page:Page):
        self.cartdetail = page.locator("#cart_contents_container")
        self.checkout = page.locator("#checkout")
        self.continueshopping = page.locator("#continue-shopping")
        self.removebag = page.locator("#remove-sauce-labs-backpack")
        self.removelight = page.locator("#remove-sauce-labs-bike-light")
        self.removebolt = page.locator("#remove-sauce-labs-bolt-t-shirt")

    def click_cartdetail(self):
        self.cartdetail.click()

    def click_checkout(self):
        self.checkout.click()

    def click_continueshopping(self):
        self.continueshopping.click()

        