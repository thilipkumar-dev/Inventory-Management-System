
import pytest

from app import create_app
from app.inventory import inventory_items


@pytest.fixture
def client():
    inventory_items.clear()

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    inventory_items.clear()


def test_missing_fields(client):
    response = client.post(
        "/items",
        json={"name": "Mouse"}
    )

    assert response.status_code == 400


def test_empty_name(client):
    response = client.post(
        "/items",
        json={
            "name": "",
            "quantity": 10,
            "price": 500
        }
    )

    assert response.status_code == 400


def test_negative_quantity(client):
    response = client.post(
        "/items",
        json={
            "name": "Mouse",
            "quantity": -5,
            "price": 500
        }
    )

    assert response.status_code == 400


def test_negative_price(client):
    response = client.post(
        "/items",
        json={
            "name": "Mouse",
            "quantity": 10,
            "price": -100
        }
    )

    assert response.status_code == 400


def test_invalid_json_type(client):
    response = client.post(
        "/items",
        data="invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400
