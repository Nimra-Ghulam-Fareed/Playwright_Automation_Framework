
import base64
import pytest


BASE_URL = "https://httpbin.org"


@pytest.fixture
def api(playwright):
    context = playwright.request.new_context(
        base_url=BASE_URL
    )
    yield context
    context.dispose()


# 1. Basic Authentication - Valid credentials
def test_basic_auth_success(api):

    credentials = "user:passwd"
    encoded = base64.b64encode(
        credentials.encode()
    ).decode()

    response = api.get(
        "/basic-auth/user/passwd",
        headers={
            "Authorization": f"Basic {encoded}"
        }
    )

    assert response.status == 200

    data = response.json()

    assert data["authenticated"] is True
    assert data["user"] == "user"


# 2. Basic Authentication - Invalid credentials
def test_basic_auth_failure(api):

    credentials = "user:wrong"
    encoded = base64.b64encode(
        credentials.encode()
    ).decode()

    response = api.get(
        "/basic-auth/user/passwd",
        headers={
            "Authorization": f"Basic {encoded}"
        }
    )

    assert response.status == 401


# 3. Bearer Token - Valid token
def test_bearer_token_success(api):

    token = "my_test_token_123"

    response = api.get(
        "/bearer",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status == 200

    data = response.json()

    assert data["authenticated"] is True
    assert data["token"] == token


# 4. Bearer Token - Missing token
def test_bearer_token_missing(api):

    response = api.get("/bearer")

    assert response.status == 401


# 5. Custom Headers validation
def test_api_headers(api):

    response = api.get(
        "/headers",
        headers={
            "X-QA-Tester": "Nimra",
            "Content-Type": "application/json"
        }
    )

    assert response.status == 200

    data = response.json()

    assert data["headers"]["X-Qa-Tester"] == "Nimra"
