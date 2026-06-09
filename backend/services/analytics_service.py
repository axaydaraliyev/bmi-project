from sqlalchemy import func

from models import BTS, HandoverLog, SignalLog, Vehicle
from services.signal_service import calculate_best_signal

M39_ROUTE_WAYPOINTS = [
    (41.2995, 69.2401),
    (41.1650, 69.0500),
    (40.9400, 68.8500),
    (40.7500, 68.6600),
    (40.4850, 68.5500),
    (40.3500, 68.1800),
    (40.1250, 67.8800),
    (39.8500, 67.4500),
    (39.6542, 66.9597),
]


def get_interpolated_route(steps_per_segment=10):
    route = []
    for i in range(len(M39_ROUTE_WAYPOINTS) - 1):
        p1 = M39_ROUTE_WAYPOINTS[i]
        p2 = M39_ROUTE_WAYPOINTS[i + 1]
        for j in range(steps_per_segment):
            f = j / steps_per_segment
            lat = p1[0] + (p2[0] - p1[0]) * f
            lon = p1[1] + (p2[1] - p1[1]) * f
            route.append((lat, lon))
    route.append(M39_ROUTE_WAYPOINTS[-1])
    return route


def dashboard_summary():
    active_bts = BTS.query.filter_by(status="active").count()
    inactive_bts = BTS.query.filter_by(status="inactive").count()
    vehicle_count = Vehicle.query.count()
    handover_count = HandoverLog.query.count()
    avg_signal = (
        SignalLog.query.with_entities(func.avg(SignalLog.signal_strength)).scalar() or 0
    )

    return {
        "active_bts": active_bts,
        "inactive_bts": inactive_bts,
        "bts_failure_detected": inactive_bts > 0,
        "vehicle_count": vehicle_count,
        "handover_count": handover_count,
        "average_signal": round(float(avg_signal), 2),
        "coverage_percentage": coverage_report()["coverage_percentage"],
    }


def coverage_report():
    covered = 0
    weak = 0
    dead = 0
    samples = []
    
    route_points = get_interpolated_route(steps_per_segment=25)

    for latitude, longitude in route_points:
        result = calculate_best_signal(latitude, longitude)
        quality = result["quality"]
        if quality == "good":
            covered += 1
        elif quality == "weak":
            weak += 1
        else:
            dead += 1

        # Biz faqat tahlil grafigi uchun bir nechta nuqtani yuboramiz (barcha 100 tasini emas)
        # Lekin foizlar barcha nuqtalar asosida hisoblanadi
        samples.append(
            {
                "latitude": latitude,
                "longitude": longitude,
                "signal_strength": result["signal_strength"],
                "quality": quality,
                "best_bts": result["best_bts"]["name"] if result["best_bts"] else None,
            }
        )

    total = len(route_points)
    return {
        "coverage_percentage": round((covered / total) * 100, 2) if total else 0,
        "weak_zone_percentage": round((weak / total) * 100, 2) if total else 0,
        "dead_zone_percentage": round((dead / total) * 100, 2) if total else 0,
        "samples": samples[::4], # Har 4-nuqtani grafik uchun olamiz
    }


def handover_report():
    logs = HandoverLog.query.order_by(HandoverLog.timestamp.desc()).limit(100).all()
    by_vehicle = (
        HandoverLog.query.with_entities(
            HandoverLog.vehicle_id, func.count(HandoverLog.id).label("count")
        )
        .group_by(HandoverLog.vehicle_id)
        .all()
    )

    return {
        "total": HandoverLog.query.count(),
        "recent": [log.to_dict() for log in logs],
        "by_vehicle": [
            {"vehicle_id": vehicle_id, "count": count}
            for vehicle_id, count in by_vehicle
        ],
    }


def bts_load_report():
    rows = (
        Vehicle.query.with_entities(Vehicle.current_bts, func.count(Vehicle.id).label("load"))
        .group_by(Vehicle.current_bts)
        .all()
    )
    bts_by_id = {bts.id: bts.name for bts in BTS.query.all()}
    return [
        {
            "bts_id": bts_id,
            "bts_name": bts_by_id.get(bts_id, "Detached"),
            "vehicle_count": load,
        }
        for bts_id, load in rows
    ]
