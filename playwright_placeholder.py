
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://demo.playwright.dev/todomvc/")

    # Locate by placeholder
    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    # Enter task
    todo_input.fill("Learn Playwright")

    # Press Enter
    todo_input.press("Enter")

    # Verify task
    task = page.get_by_text(
        "Learn Playwright",
        exact=True
    )

    assert task.is_visible()

    print("Todo task added successfully!")

    browser.close()