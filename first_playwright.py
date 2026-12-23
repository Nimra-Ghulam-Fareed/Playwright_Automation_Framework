
from playwright.sync_api import sync_playwright

# Start Playwright
with sync_playwright() as p:

    # Launch installed Chrome
    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    # Create new page
    page = browser.new_page()

    # Open website
    page.goto("https://playwright.dev/")

    # Get page information
    print("Title:", page.title())
    print("URL:", page.url)

    # Close browser
    browser.close()