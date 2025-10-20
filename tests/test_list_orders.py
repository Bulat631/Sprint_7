import pytest
import requests
import allure
from urls import Urls
from data import Flags

class TestListOrders:
    @allure.title("Проверка что при запросе списка заказов в тело ответа возвращается список заказов. Ручка: /api/v1/orders")
    @allure.description("Отправляем запрос на получение списка заказов, затем проверяем код ответа и что в теле ответа есть список orders")
    def test_list_orders_in_response_body(self):
        
        with allure.step('Получение списка заказов'):
            response = requests.get(Urls.GET_LIST_ORDER)

        assert response.status_code == 200
        assert Flags.LIST_ORDERS in response.json()