from flask import Flask, jsonify
from app.config import Config
from app.inventory import inventory_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    app.register_blueprint(inventory_bp)

    @app.route("/")
    def home():
        return jsonify({
            "message": "Inventory Management System is running"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    return app