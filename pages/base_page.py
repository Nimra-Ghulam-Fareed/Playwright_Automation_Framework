
from playwright.sync_api import Page


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def open_url(self, url):
        # self.page.goto(url)
        self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000
        )

    def click(self, locator):
        locator.click()

    def fill(self, locator, value):
        locator.fill(value)

    def get_text(self, locator):
        return locator.inner_text()

    def is_visible(self, locator):
        return locator.is_visible()

    def take_screenshot(self, name):
        self.page.screenshot(
            path=f"screenshots/{name}.png"
        )
