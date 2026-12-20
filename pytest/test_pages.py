import pytest
from playwright.sync_api import Playwright
import time

def test_demo(playwright:Playwright):
    p = playwright.chromium.launch(headless=False)
    
    context = p.new_context()
    page = context.new_page()
    
    page.goto("https://qaplayground.com/practice/tabs-windows")
    
    with context.expect_page() as page_info:
        page.locator('//*[@id="tw-open-and-return"]').click()
        
    new_page = page_info.value
    
    print(new_page.title())
        
    time.sleep(5)
    

