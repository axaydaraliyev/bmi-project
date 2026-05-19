from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from extensions import db
from models import SignalLog, Vehicle
from services.handover_service import perform_handover
from services.signal_service import calculate_best_signal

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
    required = ["id", "latitude", "longitude", "speed"]
    missing = [field for field in required if data.get(field) is None]
    if missing:
        return jsonify({"error": "Missing fields", "fields": missing}), 400

    vehicle = Vehicle.query.get(data["id"])
    if vehicle is None:
        vehicle = Vehicle(
            id=data["id"],
            name=data.get("name", f"Vehicle {data['id']}"),
            latitude=float(data["latitude"]),
            longitude=float(data["longitude"]),
            speed=float(data["speed"]),
        )
        db.session.add(vehicle)
    else:
        vehicle.latitude = float(data["latitude"])
        vehicle.longitude = float(data["longitude"])
        vehicle.speed = float(data["speed"])
        if data.get("name"):
            vehicle.name = data["name"]

    db.session.flush()
    signal = calculate_best_signal(vehicle.latitude, vehicle.longitude)
    if signal["best_bts"]:
        db.session.add(
            SignalLog(
                vehicle_id=vehicle.id,
                bts_id=signal["best_bts"]["id"],
                signal_strength=signal["signal_strength"],
            )
        )

    db.session.commit()
    handover = perform_handover(vehicle)
    return jsonify(
        {
            "vehicle": vehicle.to_dict(),
            "signal": signal,
            "handover": handover,
        }
    )

