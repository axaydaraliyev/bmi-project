from sqlalchemy import func

from models import BTS, HandoverLog, SignalLog, Vehicle
from services.signal_service import calculate_best_signal

M39_ROUTE_SAMPLE = [
    (41.2995, 69.2401),
    (40.9983, 68.7890),
    (40.7971, 68.6617),
    (40.4897, 68.7842),
    (40.1250, 67.8800),
    (39.9300, 67.1800),
    (39.6542, 66.9597),
]


def dashboard_summary():
    active_bts = BTS.query.filter_by(status="active").count()
    vehicle_count = Vehicle.query.count()
    handover_count = HandoverLog.query.count()
    avg_signal = (
        SignalLog.query.with_entities(func.avg(SignalLog.signal_strength)).scalar() or 0
    )

    return {
        "active_bts": active_bts,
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

    for latitude, longitude in M39_ROUTE_SAMPLE:
        result = calculate_best_signal(latitude, longitude)
        quality = result["quality"]
        if quality == "good":
            covered += 1
        elif quality == "weak":
            weak += 1
        else:
            dead += 1

        samples.append(
            {
                "latitude": latitude,
                "longitude": longitude,
                "signal_strength": result["signal_strength"],
                "quality": quality,
                "best_bts": result["best_bts"]["name"] if result["best_bts"] else None,
            }
        )

    total = len(M39_ROUTE_SAMPLE)
    return {
        "coverage_percentage": round((covered / total) * 100, 2) if total else 0,
        "weak_zone_percentage": round((weak / total) * 100, 2) if total else 0,
        "dead_zone_percentage": round((dead / total) * 100, 2) if total else 0,
        "samples": samples,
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

