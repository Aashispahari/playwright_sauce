from class_sauce.itemsdetail import CartDetail
from class_sauce.homepage import Homepage
from class_sauce.login import Login
from class_sauce.checkoutdetails import CheckoutDetails

def test_checkoutdetail(page):
    page.goto("https://www.saucedemo.com")
    login = Login(page)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.login_button()
    homepage = Homepage(page)
    homepage.add_bag()  
    homepage.add_light()
    homepage.add_bolt()
    homepage.click_cart()
    cartdetail = CartDetail(page)
    cartdetail.click_cartdetail()
    checkoutdetail = CheckoutDetails(page)
    checkoutdetail.enter_firstname("John")
    checkoutdetail.enter_lastname("Doe")
    checkoutdetail.enter_postalcode("12345")
    checkoutdetail.click_continue()