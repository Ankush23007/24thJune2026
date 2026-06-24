import json
from playwright.sync_api import Playwright
import pytest

filepath = "C:\\june2026_batch2_playwright_apitesting\\global_data.json"

@pytest.fixture(scope="function")
def before_each_test(playwright: Playwright):
    with open(filepath, "r") as f:
        data = json.load(f)
    request = playwright.request.new_context(base_url=data["base_url"])
    yield request
    request.dispose()
