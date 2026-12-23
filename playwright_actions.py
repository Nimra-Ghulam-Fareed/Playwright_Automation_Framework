
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto(
        "https://www.selenium.dev/selenium/web/web-form.html"
    )

    # 1. Find textbox
    name_field = page.locator("#my-text-id")

    # 2. Check visibility and enabled status
    print("Visible:", name_field.is_visible())
    print("Enabled:", name_field.is_enabled())

    # 3. Click
    name_field.click()

    # 4. Fill text
    name_field.fill("Nimra")
    # 5. Clear existing text
    name_field.clear()

    # 6. Type character by character
    name_field.press_sequentially("Nimra QA")

    # 7. Keyboard shortcut - select all
    name_field.press("Control+A")

    # Replace selected text
    name_field.fill("Nimra QA Engineer")

    # 8. Get attribute
    print("Element ID:", name_field.get_attribute("id"))
    print("Input value:", name_field.input_value())

    # 9. Password field
    # password = page.locator("#my-password")
    password = page.locator('input[name="my-password"]')
    password.fill("Test123")

    print("Password type:", password.get_attribute("type"))

    # 10. Textarea
    textarea = page.locator("textarea")
    textarea.fill("Learning Playwright Automation")

    # 11. Dropdown
    dropdown = page.locator("select[name='my-select']")
    dropdown.select_option(label="Two")

    print("Dropdown value:", dropdown.input_value())

    # 12. Checkbox - check
    checkbox1 = page.locator("#my-check-1")
    checkbox2 = page.locator("#my-check-2")

    checkbox1.uncheck()
    checkbox2.check()

    print("Checkbox 1:", checkbox1.is_checked())
    print("Checkbox 2:", checkbox2.is_checked())

    # 13. Radio button
    radio = page.locator("#my-radio-2")
    radio.check()

    print("Radio selected:", radio.is_checked())

    # 14. Submit button
    submit_button = page.get_by_role(
        "button",
        name="Submit"
    )

    print("Submit enabled:", submit_button.is_enabled())

    # Click button
    submit_button.click()

    print("Form submitted!")
    print("Current URL:", page.url)

    input("Press Enter to close browser...")

    browser.close()