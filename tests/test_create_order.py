import pytest
import requests
import allure
from data import OrderData
from urls import Urls
from data import Flags

class TestCreateOrder:
    @pytest.mark.parametrize('order_data', [OrderData.order_with_color_black, 
                                            OrderData.order_with_color_grey, 
                                            OrderData.order_with_color_black_and_grey, 
                                            OrderData.order_without_color])
    @allure.title("Проверка создания заказа с различными значениями поля цвет. Ручка: /api/v1/orders")
    @allure.description("Отправляем запрос на создание заказа с различным значением поля цвет, затем проверяем код ответа и содержание в теле ответа track")
    def test_create_order_field_color(self, order_data):
        
        with allure.step('Создание заказа'):
            order_create_response = requests.post(Urls.CREATE_ORDER, json=order_data)

        assert order_create_response.status_code == 201
        assert Flags.ORDER_TRACK in order_create_response.json()
        