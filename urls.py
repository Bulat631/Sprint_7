class Urls:
    MAIN_URL = 'https://qa-scooter.praktikum-services.ru'
    CREATE_COURIER = f'{MAIN_URL}/api/v1/courier'
    DELETE_COURIER = f'{MAIN_URL}/api/v1/courier/:id'
    LOGIN_COURIER = f'{MAIN_URL}/api/v1/courier/login'
    CREATE_ORDER = f'{MAIN_URL}/api/v1/orders'
    GET_LIST_ORDER = f'{MAIN_URL}/api/v1/orders'