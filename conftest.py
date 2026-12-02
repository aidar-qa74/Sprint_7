import random
import string
import pytest

from pages.courier_api import CourierPage
from generate_data_user import Generate

@pytest.fixture
def valid_log_in_payload():
    valid_courier_payload = Generate.valid_courier_payload()
    CourierPage.create_courier(valid_courier_payload)
    login_payload = {
        "login": valid_courier_payload["login"],
        "password": valid_courier_payload["password"],
    }
    return login_payload