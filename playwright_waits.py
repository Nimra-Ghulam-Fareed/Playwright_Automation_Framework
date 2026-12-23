
import re

from playwright.sync_api import (
    sync_playwright,
    expect,
    TimeoutError as PlaywrightTimeoutError
)


with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    # 1. Set default timeout (10 seconds)
    page.set_default_timeout(10000)

    # 2. Open website and wait for DOM
    page.goto(
        "https://the-internet.herokuapp.com/dynamic_loading/1",
        wait_until="domcontentloaded"
    )

    # 3. Wait for complete page load
    page.wait_for_load_state("load")

    # 4. Verify page title using auto-retrying assertion
    expect(page).to_have_title(
        re.compile("The Internet")
    )

    # 5. Locate Start button
    start_button = page.get_by_role(
        "button",
        name="Start"
    )

    # 6. Click - Playwright automatically waits
    start_button.click()

    # 7. Wait until loading indicator disappears
    loading = page.locator("#loading")

    loading.wait_for(
        state="hidden",
        timeout=15000
    )

    # 8. Wait for result element to become visible
    heading = page.locator("#finish h4")

    heading.wait_for(
        state="visible",
        timeout=10000
    )

    # 9. Verify result using expect
    expect(heading).to_have_text("Hello World!")

    print("Result:", heading.inner_text())

    print("All Wait Tests Passed!")

    # 10. Demonstrate timeout handling
    try:
        page.locator("#not-existing").wait_for(
            state="visible",
            timeout=2000
        )

    except PlaywrightTimeoutError:
        print("Expected timeout handled successfully!")

    input("Press Enter to close browser...")

    browser.close()
