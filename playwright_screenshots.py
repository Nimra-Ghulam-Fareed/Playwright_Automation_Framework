
from pathlib import Path

from playwright.sync_api import sync_playwright

# Create screenshot folder
screenshot_folder = (
    Path(__file__).resolve().parent / "screenshots"
)

screenshot_folder.mkdir(exist_ok=True)

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://playwright.dev/")

    # 1. Full visible page screenshot
    page.screenshot(
        path=str(screenshot_folder / "homepage.png")
    )

    # 2. Full scrollable page screenshot
    page.screenshot(
        path=str(screenshot_folder / "full_page.png"),
        full_page=True
    )

    # 3. Specific element screenshot
    heading = page.get_by_role("heading").first

    heading.screenshot(
        path=str(screenshot_folder / "heading.png")
    )

    print("All screenshots saved!")

    browser.close()