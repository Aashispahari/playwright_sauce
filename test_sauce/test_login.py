
from playwright.sync_api import sync_playwright,expect
from class_sauce.login import Login
# from class_sauce.login import Login


from dotenv import dotenv_values
config = dotenv_values()
USERNAME = config["USERNAME"]
PASSWORD = config["PASSWORD"]
URL = config["URL"]

def test_login(page):
    # with sync_playwright() as p:
    #     browser = p.chromium.launch(headless=False, slow_mo= 2000)
    #     page = browser.new_page()
    
        page.goto(URL)
        login = Login(page)
        login.enter_username(USERNAME)
        login.enter_password(PASSWORD)
        login.login_button()
        expect(page,"failed to redirect to login page").to_have_url("https://www.saucedemo.com/inventory.html")
        # expect(page).
        print("\n Redirected Sucessfully \n")