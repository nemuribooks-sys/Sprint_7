from generators import generate_created_courier_dict
from api_methods.creation_methods import CreationMethods

def generate_courier_data_only():
    return generate_created_courier_dict()

def delete_courier_by_credentials(login, password):
    """Удаляет курьера по логину и паролю"""
    login_response = CreationMethods.login_courier({
        "login": login,
        "password": password
        })
    login_response.status_code == 200
    courier_id = login_response.json().get("id")
    return CreationMethods.delete_courier(courier_id)

