
import pytest

from config.settings import BASE_URL, TIMEOUT
from utils.api_client import APIClient


@pytest.fixture(autouse=True)
def set_default_timeout(page):
    page.set_default_timeout(TIMEOUT)


@pytest.fixture
def application_url():
    return BASE_URL




@pytest.fixture
def api_client(playwright):

    client = APIClient(playwright)

    yield client

    client.close()
