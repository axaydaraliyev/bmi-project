from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from services.signal_service import calculate_best_signal

signal_bp = Blueprint("signal", __name__)


@signal_bp.post("/calculate")
@jwt_required()
def calculate_signal():
    data = request.get_json() or {}
    if data.get("latitude") is None or data.get("longitude") is None:
        return jsonify({"error": "latitude and longitude are required"}), 400

    result = calculate_best_signal(float(data["latitude"]), float(data["longitude"]))
    return jsonify(result)

