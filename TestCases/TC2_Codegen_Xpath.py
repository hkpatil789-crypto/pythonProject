from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright:Playwright):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/v1/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    page.locator("#login-button").click()

    products_label = page.locator("//div[text()='Products']")

    assert products_label.is_enabled(), "Login is not successfull"

    page.locator("div.bm-burger-button >> button").click()

    page.locator("//a[@id='logout_sidebar_link']").click()

    Login_verify = page.locator("#login-button")

    assert Login_verify.is_enabled(), "Logout is not successfull"

    context.close()
    browser.close()




with sync_playwright() as playwright:
    run(playwright)