
from config.settings import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = f"{BASE_URL}/login"

    def __init__(self, page):
        super().__init__(page)

        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role(
            "button", name="Login"
        )
        self.flash_message = page.locator("#flash")

    def open(self):
        self.open_url(self.URL)

    def login(self, username, password):
        self.fill(self.username, username)
        self.fill(self.password, password)
        self.click(self.login_button)

    def get_message(self):
        return self.get_text(self.flash_message)
