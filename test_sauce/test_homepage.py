from class_sauce.homepage import Homepage
from class_sauce.login import Login
from conftest import page

def test_homepage(page):

    page.goto("https://www.saucedemo.com")
    login = Login(page)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.login_button()
    homepage = Homepage(page)
    homepage.add_bag()
    homepage.add_light()
    homepage.add_bolt()
    homepage.add_fleece()
    homepage.remove_bag()
    homepage.remove_light()
    homepage.click_cart()

    