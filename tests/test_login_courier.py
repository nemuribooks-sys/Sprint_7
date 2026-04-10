import allure
import pytest

from api_methods.creation_methods import CreationMethods
from data import ERROR_MESSAGES


class TestLoginCourier:
    @allure.title("Авторизация курьера")
    @allure.description("Проверка авторизации курьера")
    def test_courier_login_success(self, generate_login_courier_body):
        with allure.step("Отправляем запрос на авторизацию курьера"):
            response = CreationMethods.get_courier_id(login_data=generate_login_courier_body)
        
        with allure.step("Проверяем, что получен id курьера"):
            assert response is not None
            assert isinstance(response, int)

    @allure.title("Авторизация курьера с отсутствующими обязательными полями возвращает ошибку")
    @allure.description("Проверка, что для авторизации нужно передать login и password")
    @pytest.mark.parametrize("test_data, description", [
        ({"login": "", "password": "1234"}, "пустой login"),
        ({"login": "test_login", "password": ""}, "пустой password"),
        ({"login": "", "password": ""}, "пустые login и password"),
        ])
    def test_login_missing_required_fields_returns_error(self, test_data, description):
        with allure.step("Пытаемся авторизоваться без поля 'description'"):
            response = CreationMethods.login_courier(login_data=test_data)
        
        with allure.step("Проверяем, что код ответа 400"):
            assert response.status_code == 400, f"Expected 400 for missing {description}, got {response.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            error_message = response.json().get("message", "")
        assert error_message == ERROR_MESSAGES["insufficient_login_data"], f"Ожидалось сообщение: '{ERROR_MESSAGES['insufficient_login_data']}', получено: '{error_message}'"

    @allure.title("Авторизация с неверным паролем возвращает ошибку 404")
    @allure.description("Проверка, что при неверном пароле система возвращает ошибку")
    def test_login_wrong_password_returns_error(self, generate_login_courier_body):
        courier_data = generate_login_courier_body
        
        with allure.step("Пытаемся авторизоваться с неверным паролем"):
            response = CreationMethods.login_courier(login_data={
                "login": courier_data["login"],
                "password": "wrong_password"
                })
        
        with allure.step("Проверяем, что код ответа 404"):
            assert response.status_code == 404
    
    @allure.title("Авторизация с неверным логином возвращает ошибку 404")
    @allure.description("Проверка, что при неверном логине система возвращает ошибку")
    def test_login_wrong_login_returns_error(self, generate_login_courier_body):
        courier_data = generate_login_courier_body
        
        with allure.step("Пытаемся авторизоваться с неверным логином"):
            response = CreationMethods.login_courier(login_data={
                "login": "wrong_login",
                "password": courier_data["password"]
                })
                    
        with allure.step("Проверяем, что код ответа 404"):
            assert response.status_code == 404

    @allure.title("Авторизация курьера с пустыми полями возвращает ошибку")
    @allure.description("Проверка, что если поля пустые, запрос возвращает ошибку")
    @pytest.mark.parametrize("test_data, description", [
        ({"login": "", "password": "1234"}, "пустой login"),
        ({"login": "test_login", "password": ""}, "пустой password"),
        ({"login": "", "password": ""}, "пустые login и password"),
        ])
    def test_login_empty_fields_returns_error(self, test_data, description):
        with allure.step(f"Пытаемся авторизоваться с {description}"):
            response = CreationMethods.login_courier(login_data=test_data)
        
        with allure.step("Проверяем, что код ответа 400"):
            assert response.status_code == 400, f"Expected 400 for {description}, got {response.status_code}"

    @allure.title("Авторизация с несуществующими данными возвращает ошибку 404")
    @allure.description("Проверка, что если поля заполены несуществующими данными, запрос возвращает ошибку 404")
    def test_login_nonexistent_user_returns_error(self):
        response = CreationMethods.login_courier(login_data={
            "login": "nonexistent_login_12345",
            "password": "any_password"
            })
        with allure.step("Проверяем, что код ответа 400"):
            assert response.status_code == 404, f"Expected status code 404, got {response.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            error_message = response.json().get("message", "")
        assert error_message == ERROR_MESSAGES["account_not_found"], f"Ожидалось сообщение: '{ERROR_MESSAGES['account_not_found']}', получено: '{error_message}'"

    @allure.title("Успешная авторизация возвращает id")
    def test_login_success_returns_id(self, generate_login_courier_body):
        with allure.step("Отправляем запрос на авторизацию курьера"):
            response = CreationMethods.get_courier_id(login_data=generate_login_courier_body)

        with allure.step("Проверяем, что получен id курьера"):
            assert response is not None
            assert isinstance(response, int)