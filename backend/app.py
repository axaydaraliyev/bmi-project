from flask import Flask, jsonify

from config import Config
from extensions import cors, db, jwt
from models import BTS, User, Vehicle
from routes import register_routes


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, origins=app.config["CORS_ORIGINS"])

    register_routes(app)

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

    demo_bts = [
        ("Tashkent M39-01", 41.2995, 69.2401, 18, 1800, 46),
        ("Sirdarya M39-02", 40.7971, 68.6617, 22, 2100, 47),
        ("Jizzakh M39-03", 40.1250, 67.8800, 20, 1800, 45),
        ("Samarkand M39-04", 39.6542, 66.9597, 24, 2600, 48),
    ]
    for name, lat, lon, radius, frequency, power in demo_bts:
        if not BTS.query.filter_by(name=name).first():
            db.session.add(
                BTS(
                    name=name,
                    latitude=lat,
                    longitude=lon,
                    radius=radius,
                    frequency=frequency,
                    transmission_power=power,
                    status="active",
                )
            )

    if not Vehicle.query.filter_by(id=1).first():
        db.session.add(
            Vehicle(id=1, name="M39 Test Vehicle", latitude=41.2995, longitude=69.2401, speed=80)
        )

    db.session.commit()


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
