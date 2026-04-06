import allure
import pytest

from api_methods.creation_methods import CreationMethods
from data import ERROR_MESSAGES

class TestCreateCourier:

    @allure.title("Создание курьера с рандомными данными")
    @allure.description("Проверка создания курьера с рандомными данными")
    def test_create_courier_success(self, generate_courier_body):
        with allure.step("Отправляем запрос на создание курьера с рандомными данными"):
            response = CreationMethods.created_courier(created_data=generate_courier_body)
        with allure.step("Проверяем код ответа"):
            assert response.status_code == 201, f"Expected status code 201, but got {response.status_code}"
        with allure.step("Проверяем тело ответа"):
            assert response.json() == {"ok": True}

    @allure.title("Создание двух одинаковых курьеров")
    @allure.description("Проверка, что нельзя создать двух курьеров с одинаковыми данными")
    def test_cannot_create_duplicate_courier(self, generate_courier_data_only):
        with allure.step("Создаем первого курьера"):
            response_first = CreationMethods.created_courier(created_data=generate_courier_data_only)
            assert response_first.status_code == 201
        
        with allure.step("Пытаемся создать второго курьера с теми же данными"):
            response_second = CreationMethods.created_courier(created_data=generate_courier_data_only)
        
        with allure.step("Проверяем, что получили ошибку 409"):
            assert response_second.status_code == 409, f"Expected 409, got {response_second.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            error_message = response_second.json().get("message", "")
            assert error_message == ERROR_MESSAGES["courier_already_exists"], f"Ожидалось сообщение: '{ERROR_MESSAGES['courier_already_exists']}', получено: '{error_message}'"
        
    @allure.title("Создание курьера без обязательных полей")
    @allure.description("Проверка, что для создания курьера нужно передать все обязательные поля")
    @pytest.mark.parametrize("missing_field, test_data", [
        ("login", {
            "password": "1234",
            "firstName": "Test"
            }),
        ("password", {
            "login": "test_login",
            "firstName": "Test"
            }),
        ("both", {
            "firstName": "Test"
            })
        ])
    def test_create_courier_missing_required_fields(self, missing_field, test_data):
        with allure.step(f"Пытаемся создать курьера без поля {missing_field}"):
            response = CreationMethods.created_courier(created_data=test_data)
        
        with allure.step("Проверяем, что получили ошибку 400"):
            assert response.status_code == 400, f"Expected 400, got {response.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            error_message = response.json().get("message", "")
            assert error_message == ERROR_MESSAGES["insufficient_data"], f"Ожидалось сообщение: '{ERROR_MESSAGES['insufficient_data']}', получено: '{error_message}'"

    @allure.title("Проверка кода ответа при успешном создании курьера")
    @allure.description("Запрос на создание курьера должен возвращать код 201")
    def test_create_courier_returns_201_status_code(self, generate_courier_body):
        
        with allure.step("Отправляем запрос на создание курьера"):
            response = CreationMethods.created_courier(created_data=generate_courier_body)
        
        with allure.step("Проверяем, что код ответа равен 201"):
            assert response.status_code == 201, f"Expected status code 201, but got {response.status_code}"
    
    @allure.title("Проверка кода ответа при попытке создать существующего курьера")
    @allure.description("Запрос на создание дубликата курьера должен возвращать код 409")
    def test_create_duplicate_courier_returns_409_status_code(self, generate_courier_body):
        with allure.step("Создаем первого курьера"):
            response_first = CreationMethods.created_courier(created_data=generate_courier_body)
            assert response_first.status_code == 201
        
        with allure.step("Пытаемся создать курьера с теми же данными"):
            response_second = CreationMethods.created_courier(created_data=generate_courier_body)
        
        with allure.step("Проверяем, что код ответа равен 409"):
            assert response_second.status_code == 409, f"Expected status code 409, but got {response_second.status_code}"
    
    @allure.title("Проверка кода ответа при создании курьера без обязательных полей")
    @allure.description("Запрос на создание курьера без логина должен возвращать код 400")
    def test_create_courier_missing_fields_returns_400_status_code(self):
        with allure.step("Пытаемся создать курьера без логина"):
            data_without_login = {
                "password": "1234",
                "firstName": "Test"
                }
            response = CreationMethods.created_courier(created_data=data_without_login)
            assert response.status_code == 400, f"Expected status code 400, but got {response.status_code}"
        
        with allure.step("Пытаемся создать курьера без пароля"):
            data_without_password = {
                "login": "test_login",
                "firstName": "Test"
                }
            response = CreationMethods.created_courier(created_data=data_without_password)
            assert response.status_code == 400, f"Expected status code 400, but got {response.status_code}"

    @allure.title("Успешный запрос на создание курьера возвращает ok true")
    @allure.description("Проверка, что при успешном создании курьера в ответе приходит {'ok': true}")
    def test_create_courier_success_response_body(self, generate_courier_body):
        
        with allure.step("Отправляем запрос на создание курьера"):
            response = CreationMethods.created_courier(created_data=generate_courier_body)
        
        with allure.step("Проверяем, что код ответа равен 201"):
            assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        
        with allure.step("Проверяем тело ответа"):
            response_body = response.json()
            assert response_body == {"ok": True}, f"Expected {{'ok': True}}, but got {response_body}"

    @allure.title("Создание курьера без обязательного поля возвращает ошибку")
    @allure.description("Проверка, что при отсутствии login или password запрос возвращает ошибку 400")
    @pytest.mark.parametrize("test_data, missing_field", [
        ({"password": "1234", "firstName": "Test"}, "login"),
        ({"login": "test_login", "firstName": "Test"}, "password"),
        ({"firstName": "Test"}, "login и password"),
        ({}, "все поля")
        ])
    def test_create_courier_missing_field_returns_error(self, test_data, missing_field):
        with allure.step(f"Пытаемся создать курьера без поля {missing_field}"):
            response = CreationMethods.created_courier(created_data=test_data)
        
        with allure.step("Проверяем, что код ответа 400"):
            assert response.status_code == 400, f"Expected 400 for missing {missing_field}, got {response.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            assert "Недостаточно данных для создания учетной записи" in response.text, f"Expected error message about missing data, got {response.text}"

    @allure.title("Создание курьера с существующим логином возвращает ошибку")
    @allure.description("Проверка, что нельзя создать курьера с логином, который уже используется")
    def test_create_courier_with_existing_login_returns_error(self, generate_courier_data_only):
        with allure.step("Генерируем данные и создаем первого курьера"):
            response_first = CreationMethods.created_courier(created_data=generate_courier_data_only)
            assert response_first.status_code == 201, "Первый курьер должен создаться успешно"
        
        with allure.step("Пытаемся создать курьера с теми же данными"):
            response_second = CreationMethods.created_courier(created_data=generate_courier_data_only)
        
        with allure.step("Проверяем, что код ответа 409 (Conflict)"):
            assert response_second.status_code == 409, f"Expected 409, got {response_second.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            error_message = response_second.json().get("message", "")
        assert error_message == ERROR_MESSAGES["courier_already_exists"], f"Ожидалось сообщение: '{ERROR_MESSAGES['courier_already_exists']}', получено: '{error_message}'"