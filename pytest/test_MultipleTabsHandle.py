import pytest,time
from playwright.sync_api import Playwright,expect

def test_demos(playwright:Playwright):
    
    p = playwright.chromium.launch(headless=False)
    
    context = p.new_context()
    
    page = context.new_page()
    
    page.goto("https://qaplayground.com/practice/tabs-windows")
    
    buttons = ["tw-tab-a","tw-tab-b","tw-tab-c"]
    tabs = []
    for button in buttons:
        with context.expect_page() as new_info:
            page.locator(f"//*[@id='{button}']").click()
            tabs.append(new_info)
    
    page_infos = []            
    for tab in tabs:
        page_infos.append(tab.value)
       
    
    for page_info in page_infos:
        print(page_info.url)
        print(page_info.title())
        
    time.sleep(10)