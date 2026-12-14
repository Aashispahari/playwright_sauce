from playwright.sync_api import Page

class Homepage:
    def __init__(self,page:Page):
        self.addbag = page.locator("#add-to-cart-sauce-labs-backpack")
        self.addlight = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.addbolt = page.locator("#add-to-cart-sauce-labs-bolt-t-shirt")
        self.addfleece = page.locator("#add-to-cart-sauce-labs-fleece-jacket")
        self.addonesie = page.locator("#add-to-cart-sauce-labs-onesie")
        self.addtshirt = page.locator("#add-to-cart-test.allthethings()-t-shirt-(red)")
        
        self.removebag = page.locator("#remove-sauce-labs-backpack")
        self.removelight = page.locator("#remove-sauce-labs-bike-light")
        self.removebolt = page.locator("#remove-sauce-labs-bolt-t-shirt")
        self.removefleece = page.locator("#remove-sauce-labs-fleece-jacket")
        self.removeonesie = page.locator("#remove-sauce-labs-onesie")
        self.removetshirt = page.locator("#remove-sauce-labs-test.allthethings()-t-shirt-(red)")
        self.cart = page.locator("#shopping_cart_container")



    def add_bag(self):
        self.addbag.click()

    def add_light(self):
        self.addlight.click()

    def add_bolt(self):
        self.addbolt.click()

    def add_fleece(self):
        self.addfleece.click()

    def add_onesie(self):
        self.addonesie.click()

    def add_tshirt(self):
        self.addtshirt.click()

    def remove_bag(self):
        self.removebag.click()  

    def remove_light(self):
        self.removelight.click()    

    def remove_bolt(self):
        self.removebolt.click()

    def remove_fleece(self):
        self.removefleece.click()

    def remove_onesie(self):
        self.removeonesie.click()

    def remove_tshirt(self):
        self.removetshirt.click()

    def click_cart(self):
        self.cart.click()

  

    
    