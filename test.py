from playwright.sync_api import sync_playwright,expect
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # page.goto("https://demoapps.qspiders.com/ui/fileUpload?sublist=0")
    
    # # page.locator('//*[@id="select3"]').select_option("India")
    
    # # page.locator('//*[@id="select5"]').select_option("Delhi")
    
    # # page.locator('//*[@id="demoUI"]/main/section/article[1]/aside/div/div/section[2]/section/form/article/section[3]/div/div[3]/div/select').select_option("North Delhi")
    
    # # page.locator('//*[@id="domain_a"]').check()
    # # page.locator('//*[@id="mode_b"]').check()
    # # page.locator('//*[@id="mode_e"]').check()
    # # page.locator('//*[@id="domain_a"]').is_checked()
    # # page.locator('//*[@id="mode_b"]').is_checked()
    # # page.locator('//*[@id="mode_e"]').is_checked()
    
    # # page.locator('//*[@id="attended"]').check()
    # # page.locator('//*[@id="attended"]').is_checked()
    
    # page.locator('//*[@id="resume"]').set_input_files("file1.pdf")
    
    # page.goto("https://demoapps.qspiders.com/ui/keyboard?sublist=0")
    
    # with page.expect_download() as download_info:
    #     page.locator('//*[@id="downloadButton"]').click()
        
    # download = download_info.value
    
    # download.save_as("mytextfile.txt")
    
    # page.screenshot(
    #     path="full_page.png",
    #     full_page=True
    # )
    
    # page.locator('//*[@id="demoUI"]/main/section/article/aside/div/aside/div/div/div/div/div/input').press("Enter")
    
    # page.keyboard.press("A")
    # time.sleep(2)
    # page.keyboard.press("B")
    # time.sleep(2)
    # page.keyboard.press("C")
    # time.sleep(2)
    # page.keyboard.press("Backspace")
    # time.sleep(2)
    # page.keyboard.press("Space")
    # time.sleep(2)
    # page.keyboard.press("D")
    
    page.goto("https://demoapps.qspiders.com/ui/button?sublist=0")
    
    expect(page.locator('//*[@id="btn"]')).to_be_enabled()
    expect(page.locator('//*[@id="btn"]')).to_be_disabled()
    
    time.sleep(5)

    browser.close()
