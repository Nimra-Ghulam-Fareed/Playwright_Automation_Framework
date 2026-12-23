
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/iframe")

    # Locate iframe and its editor body
    editor = page.frame_locator(
        "#mce_0_ifr"
    ).locator("body")

    # Enter text inside iframe
    editor.fill("Learning Playwright Frames")

    # Verify text
    expect(editor).to_have_text(
        "Learning Playwright Frames"
    )

    print("Iframe text:", editor.inner_text())

    print("Frame test passed!")

    browser.close()