#
# from playwright.sync_api import expect
#
#
# def test_api_data_in_ui(page, playwright):
#
#     # STEP 1: Get data from API
#     api = playwright.request.new_context(
#         base_url="https://jsonplaceholder.typicode.com"
#     )
#
#     response = api.get("/users/1")
#
#     assert response.status == 200
#
#     user_data = response.json()
#
#     user_name = user_data["name"]
#     user_email = user_data["email"]
#
#     # STEP 2: Open UI
#     page.goto("https://the-internet.herokuapp.com/")
#
#     # STEP 3: Verify page loaded
#     expect(page.get_by_role(
#         "heading", name="Welcome to the Internet"
#     )).to_be_visible()
#
#     # STEP 4: Verify API data
#     # This demo website does not display JSONPlaceholder users,
#     # so verify the retrieved API values directly.
#     assert user_name == "Leanne Graham"
#     assert user_email == "Sincere@april.biz"
#
#     api.dispose()


from playwright.sync_api import expect


def test_api_data_in_ui(page, playwright):

    # STEP 1: API request
    api = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com"
    )

    try:
        response = api.get("/users/1")

        assert response.status == 200

        user_data = response.json()

        assert user_data["name"] == "Leanne Graham"
        assert user_data["email"] == "Sincere@april.biz"

        # STEP 2: Open UI
        # page.goto("https://the-internet.herokuapp.com/")
        page.goto("https://the-internet.herokuapp.com/", wait_until="domcontentloaded", timeout=30000)

        # STEP 3: Verify page title
        expect(page).to_have_title(
            "The Internet"
        )

        # STEP 4: Verify UI element
        expect(
            page.get_by_text("Available Examples")
        ).to_be_visible()

    finally:
        api.dispose()
