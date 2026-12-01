
from flask import Blueprint, request, jsonify

inventory_bp = Blueprint("inventory", __name__)

inventory_items = [
    {
        "id": 1,
        "name": "Laptop",
        "quantity": 10,
        "price": 45000
    },
    {
        "id": 2,
        "name": "Keyboard",
        "quantity": 25,
        "price": 800
    }
]


def validate_item(data):
    if not isinstance(data, dict):
        return "JSON object required"

    if not all(key in data for key in ["name", "quantity", "price"]):
        return "Missing required fields"

    if not isinstance(data["name"], str) or not data["name"].strip():
        return "Invalid item name"

    if (
        isinstance(data["quantity"], bool)
        or not isinstance(data["quantity"], int)
        or data["quantity"] < 0
    ):
        return "Invalid quantity"

    if (
        isinstance(data["price"], bool)
        or not isinstance(data["price"], (int, float))
        or data["price"] < 0
    ):
        return "Invalid price"

    return None


@inventory_bp.route("/items", methods=["GET"])
def get_items():
    return jsonify(inventory_items), 200


@inventory_bp.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next(
        (item for item in inventory_items if item["id"] == item_id),
        None
    )

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item), 200


@inventory_bp.route("/items", methods=["POST"])
def add_item():
    data = request.get_json(silent=True)

    error = validate_item(data)

    if error:
        return jsonify({"error": error}), 400

    new_item = {
        "id": max((item["id"] for item in inventory_items), default=0) + 1,
        "name": data["name"].strip(),
        "quantity": data["quantity"],
        "price": data["price"]
    }

    inventory_items.append(new_item)

    return jsonify(new_item), 201


@inventory_bp.route("/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = next(
        (item for item in inventory_items if item["id"] == item_id),
        None
    )

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    inventory_items.remove(item)

    return jsonify({
        "message": "Item deleted successfully"
    }), 200
