import requests
import random
import string
import pytest


# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
class Generate:
# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

# генерируем логин, пароль и имя курьера
    @staticmethod
    def generate_courier_data(length=10):
        login = Generate.generate_random_string(length)
        password = Generate.generate_random_string(length)
        first_name = Generate.generate_random_string(length)
        return { "login": login, 
                "password": password, 
                "firstName": first_name, 
                }
# собираем тело запроса
    @classmethod
    def valid_courier_payload(cls, length=10):
        data_user = cls.generate_courier_data(length)
        payload = {
            "login":data_user["login"],
            "password":data_user["password"],
            "firstName":data_user["firstName"],
        }
        return payload