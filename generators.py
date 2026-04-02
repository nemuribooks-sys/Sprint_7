from faker import Faker

fake = Faker()

def generate_created_courier_dict():
    return {
        "login": fake.user_name(),
        "password": fake.password(),
        "firstname": fake.first_name()
    }