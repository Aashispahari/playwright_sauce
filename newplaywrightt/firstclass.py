from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     browser = p.webkit.launch(headless= False,slow_mo=2000)
#     page = browser.new_page()
#     url = "https://www.saucedemo.com/"
#     page.goto(url)
#     print(page.title())
#     print(page.url)
#     page.go_back()
#     page.go_forward()
#     page.reload()

#     browser1 = p.chromium.launch(headless=False,slow_mo=2000)
#     page1 =browser1.new_page()
#     page1.goto("https://www.mindrisers.com.np/")
#     print(page1.title())
#     browser.close()
#     browser1.close()

    
#headlesss 


#for devicess

with sync_playwright() as p:
    devices = p.devices["iPhone 8"]
    browser = p.chromium.launch(headless=False, slow_mo= 2000)
    page = browser.new_page(**devices)
    url = "https://www.mindrisers.com.np/"
    page.goto(url)
    page.go_back()
    page.go_forward()
    print(page.title())
    page.screenshot(path = "homepage.png",full_page=True)
    browser.close()