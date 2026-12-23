
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/hovers")

    # Locate first profile
    first_profile = page.locator(".figure").first

    # Hover over image
    first_profile.hover()

    # Find hidden caption
    caption = first_profile.locator(".figcaption")

    # Verify caption
    print("Caption visible:", caption.is_visible())

    print("Profile details:", caption.inner_text())

    assert caption.is_visible()

    print("Hover test passed!")

    browser.close()