from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from services.search_service import search_m39

search_bp = Blueprint("search", __name__)


@search_bp.get("")
@jwt_required()
def search():
    query = request.args.get("q", "")
    return jsonify({"query": query, "results": search_m39(query)})

