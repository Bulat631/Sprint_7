import pytest
import requests
import generators
from data import Url

@pytest.fixture
def create_courier():
    payload = generators.courier_data_generation()
    response = requests.post(f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=payload)
    return {
        'response': response,
        'payload': payload
    }

