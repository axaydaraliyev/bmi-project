from datetime import datetime, timedelta

from flask import current_app

from extensions import db
from models import BTS, HandoverLog
from services.signal_service import get_signal_candidates


def should_handover(vehicle):
    candidates = get_signal_candidates(vehicle.latitude, vehicle.longitude)
    if not candidates:
        return {"handover": False, "reason": "no_active_bts"}

    best = candidates[0]
    current_bts_id = vehicle.current_bts

    if current_bts_id == best["bts_id"]:
        return {"handover": False, "reason": "already_connected_to_best"}

    last_handover = (
        HandoverLog.query.filter_by(vehicle_id=vehicle.id)
        .order_by(HandoverLog.timestamp.desc())
        .first()
    )
    min_interval = timedelta(seconds=current_app.config["HANDOVER_MIN_INTERVAL_SECONDS"])
    if last_handover and datetime.utcnow() - last_handover.timestamp < min_interval:
        return {"handover": False, "reason": "ping_pong_guard_active"}

    if current_bts_id is None:
        return {
            "handover": True,
            "old_bts": None,
            "new_bts": best["bts_id"],
            "old_signal": None,
            "new_signal": best["signal_strength"],
            "reason": "initial_attach",
        }

    current_signal = None
    for candidate in candidates:
        if candidate["bts_id"] == current_bts_id:
            current_signal = candidate["signal_strength"]
            break

    if current_signal is None:
        return {
            "handover": True,
            "old_bts": current_bts_id,
            "new_bts": best["bts_id"],
            "old_signal": None,
            "new_signal": best["signal_strength"],
            "reason": "current_bts_unavailable",
        }

    hysteresis = current_app.config["HANDOVER_HYSTERESIS_DB"]
    if best["signal_strength"] > current_signal + hysteresis:
        return {
            "handover": True,
            "old_bts": current_bts_id,
            "new_bts": best["bts_id"],
            "old_signal": current_signal,
            "new_signal": best["signal_strength"],
            "reason": "better_neighbor_signal",
        }

    return {
        "handover": False,
        "reason": "hysteresis_not_met",
        "old_signal": current_signal,
        "new_signal": best["signal_strength"],
    }


def perform_handover(vehicle):
    decision = should_handover(vehicle)
    if not decision.get("handover"):
        return decision

    log = HandoverLog(
        vehicle_id=vehicle.id,
        old_bts=decision.get("old_bts"),
        new_bts=decision["new_bts"],
    )
    vehicle.current_bts = decision["new_bts"]
    db.session.add(log)
    db.session.commit()

    decision["handover_log"] = log.to_dict()
    old_station = BTS.query.get(decision.get("old_bts")) if decision.get("old_bts") else None
    new_station = BTS.query.get(decision["new_bts"])
    decision["old_bts_name"] = old_station.name if old_station else None
    decision["new_bts_name"] = new_station.name if new_station else None
    return decision
