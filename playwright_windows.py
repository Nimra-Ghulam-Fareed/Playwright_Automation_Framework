
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/windows")

    # Open new tab and capture it
    with page.expect_popup() as popup_info:

        page.get_by_role(
            "link",
            name="Click Here"
        ).click()

    new_page = popup_info.value

    # Wait for new page
    new_page.wait_for_load_state()

    # Verify new tab
    expect(
        new_page.get_by_role("heading", name="New Window")
    ).to_be_visible()

    print("New tab title:", new_page.title())

    # Open another tab manually
    second_page = browser.new_page()

    second_page.goto("https://www.selenium.dev/")

    print("Second tab:", second_page.title())

    # Count browser pages
    print("Open tabs:", len(browser.contexts[0].pages))

    browser.close()