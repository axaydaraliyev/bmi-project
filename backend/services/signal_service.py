import math

from flask import current_app

from models import BTS

WEAK_SIGNAL_THRESHOLD = -95
DEAD_ZONE_THRESHOLD = -110


def haversine_km(lat1, lon1, lat2, lon2):
    radius_km = 6371
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )
    return radius_km * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def calculate_rssi(bts, latitude, longitude):
    distance_km = max(haversine_km(latitude, longitude, bts.latitude, bts.longitude), 0.01)
    coefficient = current_app.config["SIGNAL_ENVIRONMENT_COEFFICIENT"]
    signal = bts.transmission_power - (10 * coefficient * math.log10(distance_km))
    return round(signal, 2), round(distance_km, 4)


def classify_signal(signal_strength):
    if signal_strength <= DEAD_ZONE_THRESHOLD:
        return "dead_zone"
    if signal_strength <= WEAK_SIGNAL_THRESHOLD:
        return "weak"
    return "good"


def get_signal_candidates(latitude, longitude):
    active_bts = BTS.query.filter_by(status="active").all()
    candidates = []

    for bts in active_bts:
        signal_strength, distance_km = calculate_rssi(bts, latitude, longitude)
        candidates.append(
            {
                "bts": bts,
                "bts_id": bts.id,
                "bts_name": bts.name,
                "signal_strength": signal_strength,
                "distance_km": distance_km,
                "quality": classify_signal(signal_strength),
                "in_radius": distance_km <= bts.radius,
            }
        )

    return sorted(candidates, key=lambda item: item["signal_strength"], reverse=True)


def calculate_best_signal(latitude, longitude):
    candidates = get_signal_candidates(latitude, longitude)
    if not candidates:
        return {
            "best_bts": None,
            "signal_strength": -120,
            "distance_km": None,
            "quality": "dead_zone",
            "candidates": [],
        }

    best = candidates[0]
    return {
        "best_bts": best["bts"].to_dict(),
        "signal_strength": best["signal_strength"],
        "distance_km": best["distance_km"],
        "quality": best["quality"],
        "candidates": [
            {key: value for key, value in candidate.items() if key != "bts"}
            for candidate in candidates
        ],
    }

