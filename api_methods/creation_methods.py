import requests
import allure

from url import URL 

class CreationMethods:
    @staticmethod
    @allure.step("Создание курьера")
    def created_courier(created_data: dict):
        return requests.post(URL.COURIER_ENDPOINT, json=created_data)
    
    @staticmethod
    @allure.step("Удаление курьера по id")
    def delete_courier(courier_id):
        return requests.delete(f"{URL.COURIER_ENDPOINT}/{courier_id}")
    
    @staticmethod
    @allure.step("Логин курьера")
    def login_courier(login_data: dict):
        return requests.post(URL.LOGIN_ENDPOINT, json=login_data)
    
    @staticmethod
    @allure.step("Получение id курьера по логину и паролю")
    def get_courier_id(login_data: dict):
        response = requests.post(URL.LOGIN_ENDPOINT, json=login_data)
        if response.status_code == 200:
            return response.json().get("id")
        return None
    
    @staticmethod
    @allure.step("Получение списка заказов")
    def get_orders_list(params: dict = None):
        if params is None:
            params = {}
        return requests.get(URL.ORDERS_ENDPOINT, params=params)
    
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(order_data: dict):
        return requests.post(URL.ORDERS_ENDPOINT, json=order_data)
    
    @staticmethod
    @allure.step("Получение заказа по track")
    def get_order_by_track(track):
        return requests.get(f"{URL.ORDERS_ENDPOINT}/track", params={"t": track})