class Url:
    MAIN_URL = 'https://qa-scooter.praktikum-services.ru'
    CREATE_COURIER = '/api/v1/courier'
    DELETE_COURIER = '/api/v1/courier/:id'
    LOGIN_COURIER = '/api/v1/courier/login'
    CREATE_ORDER = '/api/v1/orders'
    GET_LIST_ORDER = '/api/v1/orders'

class ResponseMessage:
    COURIER_CREATED_SUCCESS = {"ok": True}
    COURIER_CREATE_ERROR_SAME_DATA = 'Этот логин уже используется'
    COURIER_CREATE_ERROR_NO_REQUIRED_FIELDS = 'Недостаточно данных для создания учетной записи'
    LOGIN_COURIER_ERROR_NO_REQUIRED_FIELDS = 'Недостаточно данных для входа'
    LOGIN_COURIER_ERROR_INVALID_DATA = 'Учетная запись не найдена'
    

class Flags:
    COURIER_ID = 'id'
    ORDER_TRACK = 'track'
    LIST_ORDERS = 'orders'

class OrderData:
    order_with_color_black = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": [
                "BLACK"
            ]
        }   
    
    order_with_color_grey = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": [
                "GREY"
            ]
        }
    
    order_with_color_black_and_grey = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": [
                "BLACK",
                "GREY"
            ]
        }
    
    order_without_color = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": []
        }