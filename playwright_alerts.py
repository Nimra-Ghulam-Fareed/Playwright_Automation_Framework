
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # 1. JavaScript Alert - Accept
    def handle_alert(dialog):
        print("Alert type:", dialog.type)
        print("Alert message:", dialog.message)
        dialog.accept()

    page.once("dialog", handle_alert)

    page.get_by_role(
        "button", name="Click for JS Alert"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You successfully clicked an alert"
    )

    # 2. Confirm Alert - Dismiss
    def handle_confirm(dialog):
        print("Confirm:", dialog.message)
        dialog.dismiss()

    page.once("dialog", handle_confirm)

    page.get_by_role(
        "button", name="Click for JS Confirm"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You clicked: Cancel"
    )

    # 3. Prompt Alert - Enter text
    def handle_prompt(dialog):
        print("Prompt:", dialog.message)
        dialog.accept("Nimra QA Engineer")

    page.once("dialog", handle_prompt)

    page.get_by_role(
        "button", name="Click for JS Prompt"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You entered: Nimra QA Engineer"
    )

    print("All alert tests passed!")

    browser.close()
