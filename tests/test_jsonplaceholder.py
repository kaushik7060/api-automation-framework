from api.jsonplaceholder_api import JSONPlaceholderAPI
from utils.json_reader import read_json

api = JSONPlaceholderAPI()

def test_create_multiple_posts():
    posts = read_json("test_data/posts.json")

    for post in posts:
        response = api.create_post(post)

        assert response.status_code == 201

def test_get_posts(jsonplaceholder_api):
    response = jsonplaceholder_api.get_posts()

    assert response.status_code == 200