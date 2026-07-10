from core.api_client import APIClient
from core.config import REQRES_URL, REQRES_API_KEY


class ReqresAPI(APIClient):

    def __init__(self):
        self.headers = {
            "x-api-key": REQRES_API_KEY
        }

    def get_users(self):
        return self.get(
            f"{REQRES_URL}/users?page=2",
            headers=self.headers
        )

    def get_single_user(self, user_id):
        return self.get(
            f"{REQRES_URL}/users/{user_id}",
            headers=self.headers
        )

    def create_user(self, body):
        return self.post(
            f"{REQRES_URL}/users",
            body,
            headers=self.headers
        )

    def update_user(self, user_id, body):
        return self.put(
            f"{REQRES_URL}/users/{user_id}",
            body,
            headers=self.headers
        )

    def delete_user(self, user_id):
        return self.delete(
            f"{REQRES_URL}/users/{user_id}",
            headers=self.headers
        )

    def login(self, body):
        return self.post(
            f"{REQRES_URL}/login",
            body,
            headers=self.headers
        )

    def register(self, body):
        return self.post(
            f"{REQRES_URL}/register",
            body,
            headers=self.headers
        )