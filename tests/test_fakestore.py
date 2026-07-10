from api.fakestore_api import FakeStoreAPI
from utils.json_reader import read_json

api = FakeStoreAPI()

def test_add_multiple_products():
    products = read_json("test_data/products.json")

    for product in products:
        response = api.add_product(product)

        assert response.status_code == 201

def test_get_products(fakestore_api):
    response = fakestore_api.get_all_products()

    assert response.status_code == 200