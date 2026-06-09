from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from models import Vehicle
from services.live_monitoring_service import update_vehicle_location

vehicles_bp = Blueprint("vehicles", __name__)


@vehicles_bp.get("")
@jwt_required()
def list_vehicles():
    vehicles = Vehicle.query.order_by(Vehicle.id.asc()).all()
    return jsonify([vehicle.to_dict() for vehicle in vehicles])


@vehicles_bp.post("/location")
@jwt_required()
def update_location():
    data = request.get_json() or {}
    result, error = update_vehicle_location(data)
    if error:
        return jsonify(error), 400
    return jsonify(result)
