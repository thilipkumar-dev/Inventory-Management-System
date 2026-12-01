
import pytest

from app import create_app
from app.inventory import inventory_items


@pytest.fixture
def client():
    inventory_items.clear()
    inventory_items.extend([
        {"id": 1, "name": "Laptop", "quantity": 10, "price": 45000},
        {"id": 2, "name": "Keyboard", "quantity": 25, "price": 800}
    ])

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    inventory_items.clear()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_inventory(client):
    response = client.get("/items")
    assert response.status_code == 200
    assert len(response.json) == 2


def test_get_item(client):
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json["name"] == "Laptop"


def test_add_item(client):
    response = client.post(
        "/items",
        json={
            "name": "Mouse",
            "quantity": 15,
            "price": 500
        }
    )

    assert response.status_code == 201
    assert response.json["name"] == "Mouse"


def test_delete_item(client):
    response = client.delete("/items/1")

    assert response.status_code == 200
    assert response.json["message"] == "Item deleted successfully"


def test_missing_item(client):
    response = client.get("/items/999")
    assert response.status_code == 404
