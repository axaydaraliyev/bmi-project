import math
import random

from flask import current_app

from models import BTS

# Path Loss parameters
BASE_LOSS_DB = 95 # Optimized for simulation
WEAK_SIGNAL_THRESHOLD = -90
DEAD_ZONE_THRESHOLD = -100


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
    distance_km = max(haversine_km(latitude, longitude, bts.latitude, bts.longitude), 0.05)
    coefficient = current_app.config["SIGNAL_ENVIRONMENT_COEFFICIENT"]
    
    # Realistic Path Loss formula: RSSI = P_tx - (L0 + 10 * n * log10(d))
    path_loss = BASE_LOSS_DB + (10 * coefficient * math.log10(distance_km))
    signal = bts.transmission_power - path_loss
    signal = round(signal, 2)
    
    # RSRP is typically lower than RSSI
    rsrp = round(signal - 20 + random.uniform(-2, 2), 2)
    
    # SINR: higher distance -> lower SINR
    sinr_base = 30 - (distance_km * 5)
    sinr = round(max(-5, min(35, sinr_base + random.uniform(-3, 3))), 1)
    
    # Ping: 10-100ms, influenced by distance
    ping = round(15 + (distance_km * 10) + random.uniform(0, 10), 1)
    
    # Speeds based on network_type and signal quality
    is_5g = bts.network_type == "5G"
    quality_factor = max(0.1, (signal - DEAD_ZONE_THRESHOLD) / (40 - DEAD_ZONE_THRESHOLD))
    
    dl_max = 800 if is_5g else 150
    ul_max = 150 if is_5g else 40
    
    download_speed = round(dl_max * quality_factor * random.uniform(0.7, 1.0), 1)
    upload_speed = round(ul_max * quality_factor * random.uniform(0.7, 1.0), 1)

    return {
        "rssi": signal,
        "rsrp": rsrp,
        "sinr": sinr,
        "ping": ping,
        "download_speed": download_speed,
        "upload_speed": upload_speed,
        "distance_km": round(distance_km, 4)
    }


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
        metrics = calculate_rssi(bts, latitude, longitude)
        candidates.append(
            {
                "bts": bts,
                "bts_id": bts.id,
                "bts_name": bts.name,
                "signal_strength": metrics["rssi"],
                "rsrp": metrics["rsrp"],
                "sinr": metrics["sinr"],
                "ping": metrics["ping"],
                "download_speed": metrics["download_speed"],
                "upload_speed": metrics["upload_speed"],
                "distance_km": metrics["distance_km"],
                "quality": classify_signal(metrics["rssi"]),
                "in_radius": metrics["distance_km"] <= bts.radius,
            }
        )

    return sorted(candidates, key=lambda item: item["signal_strength"], reverse=True)


def calculate_best_signal(latitude, longitude):
    candidates = get_signal_candidates(latitude, longitude)
    if not candidates:
        return {
            "best_bts": None,
            "signal_strength": -120,
            "rsrp": -140,
            "sinr": -10,
            "ping": 999,
            "download_speed": 0,
            "upload_speed": 0,
            "distance_km": None,
            "quality": "dead_zone",
            "candidates": [],
        }

    best = candidates[0]
    return {
        "best_bts": best["bts"].to_dict(),
        "signal_strength": best["signal_strength"],
        "rsrp": best["rsrp"],
        "sinr": best["sinr"],
        "ping": best["ping"],
        "download_speed": best["download_speed"],
        "upload_speed": best["upload_speed"],
        "distance_km": best["distance_km"],
        "quality": best["quality"],
        "candidates": [
            {key: value for key, value in candidate.items() if key != "bts"}
            for candidate in candidates
        ],
    }
