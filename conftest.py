import pytest
import requests
import generators
from urls import Urls

@pytest.fixture
def create_courier():
    payload = generators.courier_data_generation()
    response = requests.post(Urls.CREATE_COURIER, json=payload)
    return {
        'response': response,
        'payload': payload
    }

