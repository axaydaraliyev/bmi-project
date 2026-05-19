from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

from services.analytics_service import (
    bts_load_report,
    coverage_report,
    dashboard_summary,
    handover_report,
)

analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.get("/summary")
@jwt_required()
def summary():
    return jsonify(dashboard_summary())


@analytics_bp.get("/coverage")
@jwt_required()
def coverage():
    return jsonify(coverage_report())


@analytics_bp.get("/handover")
@jwt_required()
def handovers():
    return jsonify(handover_report())


@analytics_bp.get("/bts-load")
@jwt_required()
def bts_load():
    return jsonify(bts_load_report())

