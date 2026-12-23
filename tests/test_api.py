#
# import pytest
#
# BASE_URL = "https://jsonplaceholder.typicode.com"
#
# @pytest.fixture
# def api(playwright):
#     request_context = playwright.request.new_context(
#         base_url=BASE_URL
#     )
#
#     yield request_context
#
#     request_context.dispose()
#
# # 1. GET API
# def test_get_user(api):
#     response = api.get("/users/1")
#
#     assert response.status == 200
#
#     data = response.json()
#
#     assert data["id"] == 1
#     assert data["name"] == "Leanne Graham"
#
#     print(data)
#
# # 2. POST API
# def test_create_user(api):
#     payload = {
#         "name": "Nimra",
#         "username": "nimra_qa",
#         "email": "nimra@example.com"
#     }
#
#     response = api.post("/users", data=payload)
#
#     assert response.status == 201
#
#     data = response.json()
#
#     assert data["name"] == "Nimra"
#     assert data["email"] == "nimra@example.com"
#
# # 3. PUT API
# def test_update_user(api):
#     payload = {
#         "name": "Updated Nimra",
#         "username": "updated_qa",
#         "email": "updated@example.com"
#     }
#
#     response = api.put("/users/1", data=payload)
#
#     assert response.status == 200
#
#     data = response.json()
#
#     assert data["name"] == "Updated Nimra"
#
# # 4. PATCH API
# def test_partial_update(api):
#     payload = {
#         "name": "Nimra Updated"
#     }
#
#     response = api.patch("/users/1", data=payload)
#
#     assert response.status == 200
#
#     data = response.json()
#
#     assert data["name"] == "Nimra Updated"
#
# # 5. DELETE API
# def test_delete_user(api):
#     response = api.delete("/users/1")
#
#     assert response.status == 200
#
# # 6. Negative API Testing
# def test_user_not_found(api):
#     response = api.get("/users/999999")
#
#     assert response.status == 404



import pytest


@pytest.mark.api
def test_get_user(api_client):

    response = api_client.get("/users/1")

    assert response.status == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"


@pytest.mark.api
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
    assert data["email"] == "nimra@example.com"


@pytest.mark.api
def test_delete_user(api_client):

    response = api_client.delete("/users/1")

    assert response.status == 200
