
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_reader import load_json_data


@pytest.mark.ui
@pytest.mark.parametrize(
    "data",
    load_json_data(),
    ids=lambda data: data["test_case"]
)
def test_login_with_json_data(page, data):

    login = LoginPage(page)

    login.open()

    login.login(
        data["username"],
        data["password"]
    )

    expect(login.flash_message).to_contain_text(
        data["expected_message"]
    )

