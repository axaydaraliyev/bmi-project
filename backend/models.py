from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db


class SerializerMixin:
    def to_dict(self):
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }


class User(db.Model, SerializerMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def public_dict(self):
        return {"id": self.id, "username": self.username, "email": self.email}


class BTS(db.Model, SerializerMixin):
    __tablename__ = "bts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    radius = db.Column(db.Float, nullable=False)
    frequency = db.Column(db.Float, nullable=False)
    transmission_power = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(30), nullable=False, default="active")
    
    # New telecom fields
    network_type = db.Column(db.String(20), nullable=False, default="4G")
    band = db.Column(db.String(20), nullable=False, default="Band 3")
    load_percent = db.Column(db.Float, nullable=False, default=0.0)
    connected_users = db.Column(db.Integer, nullable=False, default=0)


class Vehicle(db.Model, SerializerMixin):
    __tablename__ = "vehicles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    speed = db.Column(db.Float, nullable=False, default=0)
    current_bts = db.Column(db.Integer, db.ForeignKey("bts.id"), nullable=True)

    bts = db.relationship("BTS", foreign_keys=[current_bts])


class SignalLog(db.Model, SerializerMixin):
    __tablename__ = "signal_logs"

    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicles.id"), nullable=False)
    bts_id = db.Column(db.Integer, db.ForeignKey("bts.id"), nullable=True)
    signal_strength = db.Column(db.Float, nullable=False) # RSSI
    rsrp = db.Column(db.Float, nullable=True)
    sinr = db.Column(db.Float, nullable=True)
    ping = db.Column(db.Float, nullable=True)
    download_speed = db.Column(db.Float, nullable=True)
    upload_speed = db.Column(db.Float, nullable=True)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    vehicle = db.relationship("Vehicle")
    bts = db.relationship("BTS")

    def to_dict(self):
        data = super().to_dict()
        data["timestamp"] = self.timestamp.isoformat()
        return data


class HandoverLog(db.Model, SerializerMixin):
    __tablename__ = "handover_logs"

    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicles.id"), nullable=False)
    old_bts = db.Column(db.Integer, db.ForeignKey("bts.id"), nullable=True)
    new_bts = db.Column(db.Integer, db.ForeignKey("bts.id"), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    vehicle = db.relationship("Vehicle")
    old_station = db.relationship("BTS", foreign_keys=[old_bts])
    new_station = db.relationship("BTS", foreign_keys=[new_bts])

    def to_dict(self):
        data = super().to_dict()
        data["timestamp"] = self.timestamp.isoformat()
        return data

