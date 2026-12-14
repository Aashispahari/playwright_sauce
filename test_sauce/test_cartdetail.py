from class_sauce.itemsdetail import CartDetail
from class_sauce.homepage import Homepage
from class_sauce.login import Login

def test_cartdetail(page):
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
    cartdetail.click_checkout()