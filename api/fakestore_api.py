from core.api_client import APIClient
from core.config import FAKESTORE_URL


class FakeStoreAPI(APIClient):

    def get_all_products(self):
        return self.get(f"{FAKESTORE_URL}/products")

    def get_single_product(self, product_id):
        return self.get(f"{FAKESTORE_URL}/products/{product_id}")

    def get_categories(self):
        return self.get(f"{FAKESTORE_URL}/products/categories")

    def get_products_by_category(self, category):
        return self.get(f"{FAKESTORE_URL}/products/category/{category}")

    def add_product(self, body):
        return self.post(f"{FAKESTORE_URL}/products", body)

    def update_product(self, product_id, body):
        return self.put(f"{FAKESTORE_URL}/products/{product_id}", body)

    def delete_product(self, product_id):
        return self.delete(f"{FAKESTORE_URL}/products/{product_id}")

    def login(self, body):
        return self.post(f"{FAKESTORE_URL}/auth/login", body)


    def get_all_carts(self):
        return self.get(f"{FAKESTORE_URL}/carts")

    def get_single_cart(self, cart_id):
        return self.get(f"{FAKESTORE_URL}/carts/{cart_id}")

    def add_cart(self, body):
        return self.post(f"{FAKESTORE_URL}/carts", body)

    def update_cart(self, cart_id, body):
        return self.put(f"{FAKESTORE_URL}/carts/{cart_id}", body)

    def delete_cart(self, cart_id):
        return self.delete(f"{FAKESTORE_URL}/carts/{cart_id}")