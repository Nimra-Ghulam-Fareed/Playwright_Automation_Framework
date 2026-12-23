
from playwright.sync_api import Playwright


class APIClient:

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self, playwright: Playwright):

        self.context = playwright.request.new_context(
            base_url=self.BASE_URL,
            extra_http_headers={
                "Accept": "application/json"
            }
        )

    def get(self, endpoint):
        return self.context.get(endpoint)

    def post(self, endpoint, data):
        return self.context.post(endpoint, data=data)

    def put(self, endpoint, data):
        return self.context.put(endpoint, data=data)

    def delete(self, endpoint):
        return self.context.delete(endpoint)

    def close(self):
        self.context.dispose()
