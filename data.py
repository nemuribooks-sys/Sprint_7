COURIER_CREATE_DATA = {
    "login": "ninja",
    "password": "1234",
    "firstName": "saske"
    }

# Тестовые данные для логина
LOGIN_DATA = {
    "login": "ninja",
    "password": "1234"
    }

# Данные для заказов с разными комбинациями цветов
ORDER_WITH_BLACK = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-04-25",
    "comment": "Saske, come back to Konoha",
    "color": ["BLACK"]
    }

ORDER_WITH_GREY = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-04-25",
    "comment": "Saske, come back to Konoha",
    "color": ["GREY"]
    }

ORDER_WITH_BOTH_COLORS = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-04-25",
    "comment": "Saske, come back to Konoha",
    "color": ["BLACK", "GREY"]
    }

ORDER_WITHOUT_COLOR = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-04-25",
    "comment": "Saske, come back to Konoha",
    "color": []
    }

ERROR_MESSAGES = {
    "courier_already_exists": "Этот логин уже используется. Попробуйте другой.",
    "insufficient_data": "Недостаточно данных для создания учетной записи",
    "insufficient_login_data": "Недостаточно данных для входа",
    "account_not_found": "Учетная запись не найдена",
    "no_courier_with_this_id": "Курьера с таким id нет",
    "request_without_id": "Недостаточно данных для удаления курьера"
    }