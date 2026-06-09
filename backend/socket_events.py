from flask_jwt_extended import decode_token

from extensions import socketio
from services.coverage_service import build_heatmap
from services.live_monitoring_service import update_vehicle_location


def _authorized(auth):
    token = (auth or {}).get("token")
    if not token:
        return False
    try:
        decode_token(token)
    except Exception:
        return False
    return True


def register_socket_handlers():
    @socketio.on("connect")
    def handle_connect(auth):
        if not _authorized(auth):
            return False
        socketio.emit("socket:ready", {"status": "connected"})

    @socketio.on("vehicle:update")
    def handle_vehicle_update(payload):
        result, error = update_vehicle_location(payload or {})
        if error:
            return {"ok": False, **error}

        socketio.emit("vehicle:updated", result)
        socketio.emit("signal:updated", result["signal"])

        handover = result.get("handover") or {}
        if handover.get("handover"):
            socketio.emit("handover:created", handover)

        socketio.emit("coverage:heatmap", build_heatmap())
        return {"ok": True, **result}
