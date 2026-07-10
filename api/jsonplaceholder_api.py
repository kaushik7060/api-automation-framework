from core.api_client import APIClient
from core.config import JSON_URL

class JSONPlaceholderAPI(APIClient):

    def get_posts(self):
        return self.get(f"{JSON_URL}/posts")

    def get_single_post(self, post_id):
        return self.get(f"{JSON_URL}/posts/{post_id}")

    def create_post(self, body):
        return self.post(f"{JSON_URL}/posts", body)

    def update_post(self, post_id, body):
        return self.put(f"{JSON_URL}/posts/{post_id}", body)

    def delete_post(self, post_id):
        return self.delete(f"{JSON_URL}/posts/{post_id}")

    def get_comments(self):
        return self.get(f"{JSON_URL}/comments")

    def get_albums(self):
        return self.get(f"{JSON_URL}/albums")

    def get_photos(self):
        return self.get(f"{JSON_URL}/todos")

    def get_users(self):
        return self.get(f"{JSON_URL}/users")