import allure
import pytest

from api_methods.creation_methods import CreationMethods
from data import ORDER_WITH_BLACK, ORDER_WITH_GREY, ORDER_WITH_BOTH_COLORS, ORDER_WITHOUT_COLOR


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цветов")
    @allure.description("Проверка, что можно создать заказ с BLACK, GREY, обоими цветами и без цвета")
    @pytest.mark.parametrize("order_data, description", [
        (ORDER_WITH_BLACK, "только BLACK"),
        (ORDER_WITH_GREY, "только GREY"),
        (ORDER_WITH_BOTH_COLORS, "оба цвета (BLACK и GREY)"),
        (ORDER_WITHOUT_COLOR, "без указания цвета")
        ])
    def test_create_order_color_variants(self, order_data, description):
        with allure.step(f"Создаем заказ ({description})"):
            response = CreationMethods.create_order(order_data=order_data)
        
        with allure.step("Проверяем, что код ответа 201"):
            response.status_code == 201, f"Expected 201 for {description}, got {response.status_code}"
        
        with allure.step("Проверяем наличие track в ответе"):
            response_body = response.json()
            assert "track" in response_body, f"Response for {description} does not contain 'track'"
            assert isinstance(response_body["track"], int)
            assert response_body["track"] > 0

    @allure.title("Тело ответа при создании заказа содержит track")
    @allure.description("Проверка, что в ответе на создание заказа присутствует поле track")
    def test_create_order_response_contains_track(self):
        with allure.step("Отправляем запрос на создание заказа"):
            response = CreationMethods.create_order(order_data=ORDER_WITH_BLACK)
        
        with allure.step("Проверяем, что код ответа 201"):
            response.status_code == 201, f"Expected 201, got {response.status_code}"
        
        with allure.step("Проверяем, что тело ответа содержит поле track"):
            response_body = response.json()
            assert "track" in response_body, f"Response body does not contain 'track'. Got: {response_body}"
        
        with allure.step("Проверяем, что track является целым числом"):
            track = response_body["track"]
            assert isinstance(track, int), f"Track should be int, got {type(track)}"
        
        with allure.step("Проверяем, что track положительный"):
            assert track > 0, f"Track should be positive, got {track}"