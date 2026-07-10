from dotenv import load_dotenv
import os

load_dotenv()

REQRES_URL = os.getenv("REQRES_URL")
FAKESTORE_URL = os.getenv("FAKESTORE_URL")
JSON_URL = os.getenv("JSON_URL")

REQRES_API_KEY = os.getenv("REQRES_API_KEY")