from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from extensions import db, socketio
from models import BTS
from services.bts_service import set_bts_status
from services.coverage_service import build_heatmap

bts_bp = Blueprint("bts", __name__)

REQUIRED_FIELDS = [
    "name",
    "latitude",
    "longitude",
    "radius",
    "frequency",
    "transmission_power",
]


def validate_payload(data, partial=False):
    missing = [field for field in REQUIRED_FIELDS if not partial and data.get(field) is None]
    if missing:
        return f"Missing fields: {', '.join(missing)}"

    for field in ["latitude", "longitude", "radius", "frequency", "transmission_power"]:
        if field in data:
            try:
                float(data[field])
            except (TypeError, ValueError):
                return f"{field} must be numeric"
    if "status" in data and data["status"] not in {"active", "inactive"}:
        return "status must be active or inactive"
    return None


@bts_bp.get("")
@jwt_required()
def list_bts():
    stations = BTS.query.order_by(BTS.id.asc()).all()
    return jsonify([station.to_dict() for station in stations])


@bts_bp.post("")
@jwt_required()
def create_bts():
    data = request.get_json() or {}
    error = validate_payload(data)
    if error:
        return jsonify({"error": error}), 400

    station = BTS(
        name=data["name"],
        latitude=float(data["latitude"]),
        longitude=float(data["longitude"]),
        radius=float(data["radius"]),
        frequency=float(data["frequency"]),
        transmission_power=float(data["transmission_power"]),
        status=data.get("status", "active"),
    )
    db.session.add(station)
    db.session.commit()
    return jsonify(station.to_dict()), 201


@bts_bp.put("/<int:bts_id>")
@jwt_required()
def update_bts(bts_id):
    station = BTS.query.get_or_404(bts_id)
    data = request.get_json() or {}
    error = validate_payload(data, partial=True)
    if error:
        return jsonify({"error": error}), 400

    for field in REQUIRED_FIELDS + ["status"]:
        if field in data:
            setattr(station, field, data[field])
    db.session.commit()
    return jsonify(station.to_dict())


@bts_bp.delete("/<int:bts_id>")
@jwt_required()
def delete_bts(bts_id):
    station = BTS.query.get_or_404(bts_id)
    db.session.delete(station)
    db.session.commit()
    return jsonify({"deleted": True, "id": bts_id})


@bts_bp.put("/<int:bts_id>/status")
@jwt_required()
def update_bts_status(bts_id):
    data = request.get_json() or {}
    station, error = set_bts_status(bts_id, data.get("status"))
    if error:
        status_code = 404 if error["error"] == "BTS not found" else 400
        return jsonify(error), status_code
    socketio.emit("bts:status_changed", station)
    socketio.emit("coverage:heatmap", build_heatmap())
    return jsonify(station)
