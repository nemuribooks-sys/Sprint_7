import pytest

from api_methods.creation_methods import CreationMethods
from generators import generate_created_courier_dict

@pytest.fixture
def generate_courier_data_only():
    return generate_created_courier_dict()

@pytest.fixture
def create_random_courier():
    created_body = generate_created_courier_dict()
    response = CreationMethods.created_courier(created_data=created_body)
    courier_id = response.json()['courierid']
    yield courier_id


@pytest.fixture(scope="function")
def generate_courier_body():
    created_body = generate_created_courier_dict()

    yield created_body

    courier_id = CreationMethods.get_courier_id(created_body)
    CreationMethods.delete_courier(courier_id)

@pytest.fixture(scope="function")
def generate_login_courier_body():
    courier_data = generate_created_courier_dict()

    create_response = CreationMethods.created_courier(created_data=courier_data)

    if create_response.status_code == 201:
        # Возвращаем данные для логина
        login_body = {
            "login": courier_data["login"],
            "password": courier_data["password"]
            }

    yield login_body
    
    login_response = CreationMethods.login_courier(login_body)
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        if courier_id:
            CreationMethods.delete_courier(courier_id)
    else:
        yield None

