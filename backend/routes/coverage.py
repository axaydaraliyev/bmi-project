from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

from services.coverage_service import build_heatmap

coverage_bp = Blueprint("coverage", __name__)


@coverage_bp.get("/heatmap")
@jwt_required()
def heatmap():
    return jsonify(build_heatmap())
