
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    # Create sample file
    file_path = (
        Path(__file__).resolve().parent
        / "qa_sample.txt"
    )

    file_path.write_text(
        "Nimra QA Engineer - Playwright Upload",
        encoding="utf-8"
    )

    page.goto("https://the-internet.herokuapp.com/upload")

    # Select file
    page.locator("#file-upload").set_input_files(
        str(file_path)
    )

    # Click Upload
    page.locator("#file-submit").click()

    # Verify successful upload
    expect(
        page.get_by_role("heading", name="File Uploaded!")
    ).to_be_visible()

    expect(
        page.locator("#uploaded-files")
    ).to_have_text("qa_sample.txt")

    print("File uploaded successfully!")

    browser.close()