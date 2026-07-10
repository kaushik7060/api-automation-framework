from api.reqres_api import ReqresAPI
from utils.json_reader import read_json

api = ReqresAPI()

def test_create_multiple_users():
    users = read_json("test_data/users.json")

    for user in users:
        response = api.create_user(user)
        print(response.status_code)
        print(response.text)
        assert response.status_code == 201

        response_data = response.json()

        assert response_data["name"] == user["name"]
        assert response_data["job"] == user["job"]
def test_get_users(reqres_api):
    response = reqres_api.get_users()

    assert response.status_code == 200