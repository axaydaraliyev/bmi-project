from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from models import Vehicle
from services.handover_service import perform_handover

handover_bp = Blueprint("handover", __name__)


@handover_bp.post("/check")
@jwt_required()
def check_handover():
    data = request.get_json() or {}
    vehicle_id = data.get("vehicle_id")
    if not vehicle_id:
        return jsonify({"error": "vehicle_id is required"}), 400

    vehicle = Vehicle.query.get_or_404(vehicle_id)
    return jsonify(perform_handover(vehicle))

