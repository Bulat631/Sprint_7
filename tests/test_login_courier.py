import pytest
import requests
import generators
import allure
from urls import Urls
from data import Flags
from data import ResponseMessage

class TestLoginCourier:
    @allure.title("Проверка успешной авторизации курьера с валидными данными и наличие в ответе id. Ручка: /api/v1/courier/login")
    @allure.description("Отправляем запрос на авторизацию с валидными данными, затем проверяем код ответа и наличие id в ответе")
    def test_login_courier_with_valid_value(self, create_courier):
        
        with allure.step('Авторизация курьера'):
            login_courier_response = requests.post(Urls.LOGIN_COURIER, json=create_courier['payload'])

        assert login_courier_response.status_code == 200
        assert Flags.COURIER_ID in login_courier_response.json()
    
    @allure.title("Проверка наличия ошибки при попытке авторизовать под несуществующим пользователем. Ручка: /api/v1/courier/login")
    @allure.description("Отправляем запрос с несуществуюей парой логин и пароль, затем проверяем код ответа и текст ошибки")
    def test_login_courier_nonexistent_user(self):
        payload = {
            "login": 'Ekaterina',
            "password": '64972168',
            }
        
        with allure.step('Авторизация курьера'):
            login_courier_response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert login_courier_response.status_code == 404
        assert login_courier_response.json()['message'] == ResponseMessage.LOGIN_COURIER_ERROR_INVALID_DATA

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title("Проверка наличия ошибки если не указать логин или пароль. Ручка: /api/v1/courier/login")
    @allure.description("Отправляем запрос на авторизацию не передавая одно из полей, затем проверяем код ответа и текст ошибки")
    def test_login_courier_without_login_or_password(self, field, create_courier):
        payload = create_courier['payload']
        del payload['firstName']
        del payload[field]

        with allure.step('Авторизация курьера'):
            login_courier_response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert login_courier_response.status_code == 400
        assert login_courier_response.json()['message'] == ResponseMessage.LOGIN_COURIER_ERROR_NO_REQUIRED_FIELDS

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title("Проверка наличия ошибки если неверно указать логин или пароль. Ручка: /api/v1/courier/login")
    @allure.description("Отправляем запрос на авторизацию указывая неверный логин или пароль, затем проверяем код ответа и текст ошибки")
    def test_login_courier_with_invalid_login_or_password(self, field, create_courier):
        payload = create_courier['payload']
        del payload['firstName']
        payload[field] = 'logpass'

        with allure.step('Авторизация курьера'):
            login_courier_response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert login_courier_response.status_code == 404
        assert login_courier_response.json()['message'] == ResponseMessage.LOGIN_COURIER_ERROR_INVALID_DATA