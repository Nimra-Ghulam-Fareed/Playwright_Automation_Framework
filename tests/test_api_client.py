
import pytest
from utils.api_client import APIClient


@pytest.fixture
def api_client(playwright):

    client = APIClient(playwright)

    yield client

    client.close()





def test_get_user(api_client):

    response = api_client.get("/users/1")

    assert response.status == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"


def test_create_user(api_client):

    payload = {
        "name": "Nimra",
        "username": "nimra_qa",
        "email": "nimra@example.com"
    }

    response = api_client.post("/users", payload)

    assert response.status == 201

    data = response.json()

    assert data["name"] == "Nimra"
    assert data["username"] == "nimra_qa"


def test_delete_user(api_client):

    response = api_client.delete("/users/1")

    assert response.status == 200
