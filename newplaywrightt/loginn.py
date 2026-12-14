from playwright.sync_api import sync_playwright,expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless= False, slow_mo= 2000)
    page = browser.new_page()
    url = "https://www.saucedemo.com/"
    page.goto(url)
    username = page.locator("#user-name")
    password = page.get_by_placeholder("Password")
    login_button = page.get_by_role("button", name="Login")
    username.fill("standard_user")
    username.press("Control+A")
    username.press("Control+C")
    username.clear()
    username.press("Control+V")
    password.fill("secret_sauce")
    login_button.click()
    #assertion for validation
    expect(page,"failed to redirect to login page").to_have_url("https://www.saucedemo.com/product.html")
    browser.close()
