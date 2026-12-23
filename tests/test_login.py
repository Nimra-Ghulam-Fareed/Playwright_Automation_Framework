
import re
from playwright.sync_api import expect

from pages.login_page import LoginPage


def test_valid_login(page):

    login = LoginPage(page)

    login.open()
    login.login("tomsmith", "SuperSecretPassword!")

    expect(page).to_have_url(
        re.compile(r".*/secure")
    )

    expect(
        page.get_by_role(
            "heading",
            name="Secure Area",
            exact=True
        )
    ).to_be_visible()


def test_invalid_login(page):

    login = LoginPage(page)

    login.open()
    login.login("wrong_user", "wrong_password")

    expect(login.flash_message).to_contain_text(
        "Your username is invalid!"
    )
