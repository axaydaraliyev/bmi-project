import os
from functools import wraps
import flask_jwt_extended

from flask import Flask, jsonify

from config import Config
from extensions import cors, db, jwt, socketio
from models import BTS, User, Vehicle
from routes import register_routes
from socket_events import register_socket_handlers


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, origins=app.config["CORS_ORIGINS"])
    socketio.init_app(app, cors_allowed_origins=app.config["CORS_ORIGINS"])

    register_routes(app)
    register_socket_handlers()

    @app.get("/")
    def root():
        return jsonify(
            {
                "service": "m39-monitoring-api",
                "status": "ok",
                "frontend": "http://localhost:5173",
                "health": "/api/health",
            }
        )

    @app.get("/api")
    def api_index():
        return jsonify(
            {
                "service": "m39-monitoring-api",
                "endpoints": {
                    "auth": ["/api/auth/login", "/api/auth/register"],
                    "bts": ["/api/bts"],
                    "vehicles": ["/api/vehicles", "/api/vehicles/location"],
                    "signal": ["/api/signal/calculate"],
                    "coverage": ["/api/coverage/heatmap"],
                    "handover": ["/api/handover/check"],
                    "search": ["/api/search?q=m39"],
                    "analytics": [
                        "/api/analytics/summary",
                        "/api/analytics/coverage",
                        "/api/analytics/handover",
                        "/api/analytics/bts-load",
                    ],
                },
            }
        )

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "service": "m39-monitoring-api"})

    @app.cli.command("init-db")
    def init_db():
        db.create_all()
        print("Database tables created.")

    @app.cli.command("seed-demo")
    def seed_demo():
        seed_demo_data()
        print("Demo data inserted.")

    return app


def seed_demo_data():
    if not User.query.filter_by(username="admin").first():
        user = User(username="admin", email="admin@m39.local")
        user.set_password("admin123")
        db.session.add(user)

    # Clear existing BTS to ensure we have exactly 9 as requested
    BTS.query.delete()

    # 9 BTS stations following the curved M39 route
    # Fine-tuned for Sirdarya and Bulungur areas to ensure seamless connection
    demo_bts = [
        ("Tashkent City M39-01", 41.2995, 69.2401, 22, 1800, 46, "5G", "n78", 45.5, 128),
        ("Zangiota M39-02", 41.1650, 69.0500, 18, 2100, 47, "4G", "Band 1", 62.0, 84),
        ("Chinoz Crossing M39-03", 40.9400, 68.8500, 24, 1800, 45, "4G", "Band 3", 38.2, 56),
        ("Sirdarya Region M39-04", 40.7500, 68.6600, 20, 2600, 48, "5G", "n78", 51.0, 110),
        ("Guliston Junction M39-05", 40.4850, 68.5500, 28, 1800, 46, "4G", "Band 3", 30.5, 45),
        ("Oqoltin M39-06", 40.3500, 68.1800, 22, 2100, 47, "4G", "Band 1", 42.0, 72),
        ("Jizzakh Gateway M39-07", 40.1250, 67.8800, 26, 1800, 45, "4G", "Band 3", 35.2, 60),
        ("Bulungur Hub M39-08", 39.8500, 67.4500, 24, 2600, 48, "5G", "n78", 55.0, 120),
        ("Samarkand Terminal M39-09", 39.6542, 66.9597, 28, 1800, 46, "5G", "n78", 48.0, 95),
    ]
    for name, lat, lon, radius, freq, power, net_type, band, load, users in demo_bts:
        db.session.add(
            BTS(
                name=name,
                latitude=lat,
                longitude=lon,
                radius=radius,
                frequency=freq,
                transmission_power=power,
                status="active",
                network_type=net_type,
                band=band,
                load_percent=load,
                connected_users=users
            )
        )

    if not Vehicle.query.filter_by(id=1).first():
        db.session.add(
            Vehicle(id=1, name="M39 Test Vehicle", latitude=41.2995, longitude=69.2401, speed=80)
        )

    db.session.commit()


app = create_app()


if __name__ == "__main__":
    debug = os.getenv("FLASK_ENV") == "development"
    socketio.run(app, host="0.0.0.0", port=5001, debug=debug, allow_unsafe_werkzeug=debug)
