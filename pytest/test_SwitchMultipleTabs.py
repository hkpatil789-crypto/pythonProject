from ast import Assert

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
            assert new_info.value.title() == "Practice Elements"
            new_info.value.get_by_test_id("new-practice-card-tabs-windows").click()
            break
        
    time.sleep(10)