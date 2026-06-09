from extensions import db
from models import SignalLog, Vehicle
from services.handover_service import perform_handover
from services.signal_service import calculate_best_signal


def update_vehicle_location(data):
    required = ["id", "latitude", "longitude", "speed"]
    missing = [field for field in required if data.get(field) is None]
    if missing:
        return None, {"error": "Missing fields", "fields": missing}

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
                rsrp=signal.get("rsrp"),
                sinr=signal.get("sinr"),
                ping=signal.get("ping"),
                download_speed=signal.get("download_speed"),
                upload_speed=signal.get("upload_speed"),
            )
        )

    db.session.commit()
    handover = perform_handover(vehicle)
    return {
        "vehicle": vehicle.to_dict(),
        "signal": signal,
        "handover": handover,
    }, None
