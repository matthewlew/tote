from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto('http://localhost:3000')
        page.wait_for_timeout(2000)

        # Press Escape on loc screen
        page.keyboard.press('Escape')
        page.wait_for_timeout(500)
        page.screenshot(path='screenshot_keys_1.png')

        browser.close()

run()
