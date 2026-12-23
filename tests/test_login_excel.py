
import pytest

from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_reader import load_excel_data


LOGIN_DATA = load_excel_data()


@pytest.mark.parametrize(
    "data",
    LOGIN_DATA,
    ids=[item["test_case"] for item in LOGIN_DATA]
)
def test_login_from_excel(page, data):

    login_page = LoginPage(page)

    # Open login page
    login_page.open()

    # Enter Excel credentials
    login_page.login(
        data["username"],
        data["password"]
    )

    # Verify expected message
    expect(
        login_page.flash_message
    ).to_contain_text(
        data["expected_message"]
    )
