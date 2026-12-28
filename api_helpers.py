import requests
from uuid import uuid4

BASE_URL = "https://qa-stellarburgers.education-services.ru/api"


def make_user():
    return {
        "email": f"ui_diplom_{uuid4().hex[:10]}@example.com",
        "password": "Password123!",
        "name": "UI Тест",
    }


def register_user(user):
    response = requests.post(f"{BASE_URL}/auth/register", json=user, timeout=30)
    response.raise_for_status()
    return response.json()


def create_order(token, ingredient_ids):
    response = requests.post(
        f"{BASE_URL}/orders",
        headers={"Authorization": token},
        json={"ingredients": ingredient_ids},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["order"]["number"]


def get_ingredient_ids():
    response = requests.get(f"{BASE_URL}/ingredients", timeout=30)
    response.raise_for_status()
    return [item["_id"] for item in response.json()["data"][:2]]
