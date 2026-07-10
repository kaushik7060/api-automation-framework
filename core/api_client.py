import requests
from core.logger import logger

class APIClient:

    def get(self, url, headers=None):
        logger.info(f"GET Request: {url}")
        response = requests.get(url, headers=headers)
        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.text}")
        return response

    def post(self, url, body, headers=None):
        logger.info(f"POST Request: {url}")
        logger.info(f"Request Body: {body}")
        response = requests.post(url, json=body, headers=headers)
        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.text}")
        return response

    def put(self, url, body, headers=None):
        logger.info(f"PUT Request: {url}")
        logger.info(f"Request Body: {body}")
        response = requests.put(url, json=body, headers=headers)
        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.text}")
        return response

    def delete(self, url, headers=None):
        logger.info(f"DELETE Request: {url}")
        response = requests.delete(url, headers=headers)
        logger.info(f"Status Code: {response.status_code}")
        return response