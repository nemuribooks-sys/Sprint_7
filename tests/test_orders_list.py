import allure

from api_methods.creation_methods import CreationMethods


class TestGetOrdersList:
    
    @allure.title("Получение списка заказов")
    @allure.description("Проверка, что ручка возвращает список заказов")
    def test_orders_list_returns_list(self):
        with allure.step("Отправляем запрос на получение списка заказов"):
            response = CreationMethods.get_orders_list()
        
        with allure.step("Проверяем, что код ответа 200"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Проверяем, что тело ответа содержит список"):
            response_body = response.json()
            assert "orders" in response_body, f"Response does not contain 'orders' field. Got: {response_body}"
        
        with allure.step("Проверяем, что orders является списком"):
            orders = response_body["orders"]
            assert isinstance(orders, list), f"Orders should be a list, got {type(orders)}"