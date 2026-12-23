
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

    # 1. Role locator
    heading = page.get_by_role(
        "heading",
        name="Web form"
    )

    assert heading.is_visible()

    # 2. Label locator
    text_box = page.get_by_label("Text input")
    text_box.fill("Nimra QA Engineer")

    # 3. Password label locator
    password = page.get_by_label("Password")
    password.fill("Test123")

    # 4. Textarea locator
    textarea = page.get_by_label("Textarea")
    textarea.fill("Learning Playwright Automation")

    # 5. CSS selector
    css_element = page.locator("#my-text-id")
    print("CSS value:", css_element.input_value())

    # 6. Attribute selector
    attribute_element = page.locator(
        "input[name='my-text']"
    )
    print("Attribute value:", attribute_element.input_value())

    # 7. XPath locator
    xpath_element = page.locator(
        "xpath=//input[@id='my-text-id']"
    )
    print("XPath value:", xpath_element.input_value())

    # 8. Get by text
    text_element = page.get_by_text(
        "Web form",
        exact=True
    )
    print("Heading visible:", text_element.is_visible())

    # 9. Get by role - button
    submit_button = page.get_by_role(
        "button",
        name="Submit"
    )

    print("Button enabled:", submit_button.is_enabled())

    # 10. Count matching elements
    inputs = page.locator("input")

    print("Total input fields:", inputs.count())

    assert text_box.input_value() == "Nimra QA Engineer"
    assert password.input_value() == "Test123"

    print("All locator tests passed!")

    input("Press Enter to close browser...")

    browser.close()