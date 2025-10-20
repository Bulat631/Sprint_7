import pytest
import requests
import allure
from urls import Urls
from data import ResponseMessage
import generators

class TestCreateCourier:
    @allure.title("Проверка успешного создание курьера с корректными данными. Ручка: /api/v1/courier")
    @allure.description("Отправляем запрос на создание курьера, затем проверям код ответа и текст тела ответа")
    def test_create_courier_success(self):
        payload = generators.courier_data_generation()
        
        with allure.step('Создание курьера'):
            create_courier_response = requests.post(Urls.CREATE_COURIER, json=payload)

        assert create_courier_response.status_code == 201
        assert create_courier_response.json() == ResponseMessage.COURIER_CREATED_SUCCESS

    @allure.title("Проверка что нельзя создать двух одинаковых курьеров и что сообщение об ошибке содержит верный текст. Ручка: /api/v1/courier")
    @allure.description("Отправляем запрос на создание курьера с одинаковыми данными, затем проверяем код ответа и текст ошибки")
    def test_create_courier_same_data(self, create_courier):
        payload = create_courier['payload']

        with allure.step('Создание курьера'):
            response_same_data = requests.post(Urls.CREATE_COURIER, json=payload)

        assert response_same_data.status_code == 409
        assert response_same_data.json()['message'] == ResponseMessage.COURIER_CREATE_ERROR_SAME_DATA

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title("Проверка что ответ содержит верный код и сообщение при попытке создания курьера без обязательного поля login. Ручка: /api/v1/courier")
    @allure.description("Отправляем запрос на создание курьера, затем проверяем код ответа и текст ошибки")
    def test_create_courier_without_login(self, field):
        payload = generators.courier_data_generation()
        del payload[field]

        with allure.step('Создание курьера'):
            create_courier_response = requests.post(Urls.CREATE_COURIER, json=payload)

        assert create_courier_response.status_code == 400
        assert create_courier_response.json()['message'] == ResponseMessage.COURIER_CREATE_ERROR_NO_REQUIRED_FIELDS

