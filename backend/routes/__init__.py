from routes.analytics import analytics_bp
from routes.auth import auth_bp
from routes.bts import bts_bp
from routes.coverage import coverage_bp
from routes.handover import handover_bp
from routes.search import search_bp
from routes.signal import signal_bp
from routes.vehicles import vehicles_bp


def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(bts_bp, url_prefix="/api/bts")
    app.register_blueprint(coverage_bp, url_prefix="/api/coverage")
    app.register_blueprint(vehicles_bp, url_prefix="/api/vehicles")
    app.register_blueprint(signal_bp, url_prefix="/api/signal")
    app.register_blueprint(handover_bp, url_prefix="/api/handover")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")
    app.register_blueprint(search_bp, url_prefix="/api/search")
