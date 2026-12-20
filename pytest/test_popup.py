import pytest
from playwright.sync_api import Playwright
import time

def test_demos(playwright:Playwright):
    p = playwright.chromium.launch(headless=False)
    context = p.new_context()
    page = context.new_page()
    
    page.goto("https://qaplayground.com/practice/tabs-windows")
    
    
    
    with page.expect_popup() as new_popup:
        page.locator('//*[@id="tw-popup-btn"]').click()
        
    popup_info = new_popup.value
    print(popup_info.title())
    time.sleep(10)