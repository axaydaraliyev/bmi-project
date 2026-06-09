from services.signal_service import calculate_best_signal

M39_ROUTE = [
    (41.2995, 69.2401),
    (40.9983, 68.7890),
    (40.7971, 68.6617),
    (40.4897, 68.7842),
    (40.1250, 67.8800),
    (39.9300, 67.1800),
    (39.6542, 66.9597),
]

RSSI_MIN = -120
RSSI_MAX = -55


def classify_heatmap_signal(signal_strength):
    if signal_strength <= -110:
        return "dead_zone"
    if signal_strength <= -95:
        return "weak"
    if signal_strength <= -75:
        return "medium"
    return "excellent"


def normalize_signal(signal_strength):
    clamped = max(RSSI_MIN, min(RSSI_MAX, signal_strength))
    return round((clamped - RSSI_MIN) / (RSSI_MAX - RSSI_MIN), 3)


def interpolate_route_points(steps_per_segment=4):
    points = []
    for index in range(len(M39_ROUTE) - 1):
        start_lat, start_lon = M39_ROUTE[index]
        end_lat, end_lon = M39_ROUTE[index + 1]
        for step in range(steps_per_segment):
            ratio = step / steps_per_segment
            points.append(
                (
                    start_lat + ((end_lat - start_lat) * ratio),
                    start_lon + ((end_lon - start_lon) * ratio),
                )
            )
    points.append(M39_ROUTE[-1])
    return points


def build_heatmap():
    samples = []
    offsets = [
        (0, 0),
        (0.055, 0),
        (-0.055, 0),
        (0, 0.055),
        (0, -0.055),
    ]

    for latitude, longitude in interpolate_route_points():
        for lat_offset, lon_offset in offsets:
            sample_lat = round(latitude + lat_offset, 5)
            sample_lon = round(longitude + lon_offset, 5)
            result = calculate_best_signal(sample_lat, sample_lon)
            signal_strength = result["signal_strength"]
            samples.append(
                {
                    "latitude": sample_lat,
                    "longitude": sample_lon,
                    "signal_strength": signal_strength,
                    "quality": classify_heatmap_signal(signal_strength),
                    "intensity": normalize_signal(signal_strength),
                    "best_bts": result["best_bts"]["name"] if result["best_bts"] else None,
                }
            )

    return {
        "samples": samples,
        "total": len(samples),
    }
