import pytest
from api.reqres_api import ReqresAPI
from api.fakestore_api import FakeStoreAPI
from api.jsonplaceholder_api import JSONPlaceholderAPI

@pytest.fixture(scope = "session")
def reqres_api():
    return ReqresAPI()
@pytest.fixture(scope = "session")
def fakestore_api():
    return FakeStoreAPI()
@pytest.fixture(scope = "session")
def jsonplaceholder_api():
    return JSONPlaceholderAPI()