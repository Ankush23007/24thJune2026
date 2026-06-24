import json
from pathlib import Path
from playwright.sync_api import APIRequestContext
import pytest

file_path = Path(__file__).resolve().parents[1] / "global_data.json"
@pytest.mark.order(1)
@pytest.mark.parametrize("pid", [1225, 1709, 1710])
@pytest.mark.dependency(scope="session", name="create_cart")
def test_create_new_cart(pid, before_each_test: APIRequestContext):
        payload = {"productId": pid}
        response = before_each_test.post("/carts", data=payload)
        with open(file_path, "r") as file:
            data = json.load(file)
           
        assert response.status == 201
        print(json.dumps(response.json(),indent=4))
        data["cart_id"] = response.json()["cartId"]
        with open(file_path, "w") as file:
            json.dump(data, file,indent=4)
        #creating a new item_id list in the global_data.json file
        data["item_id"] = []
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)
