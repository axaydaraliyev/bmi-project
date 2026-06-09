from extensions import db
from models import BTS

VALID_BTS_STATUSES = {"active", "inactive"}


def set_bts_status(bts_id, status):
    if status not in VALID_BTS_STATUSES:
        return None, {"error": "status must be active or inactive"}

    station = BTS.query.get(bts_id)
    if station is None:
        return None, {"error": "BTS not found"}

    station.status = status
    db.session.commit()
    return station.to_dict(), None
