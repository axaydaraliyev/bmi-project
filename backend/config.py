import os
from datetime import timedelta

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=8)
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/m39_monitoring"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    SIGNAL_ENVIRONMENT_COEFFICIENT = float(
        os.getenv("SIGNAL_ENVIRONMENT_COEFFICIENT", "3.2")
    )
    HANDOVER_HYSTERESIS_DB = float(os.getenv("HANDOVER_HYSTERESIS_DB", "4"))
    HANDOVER_MIN_INTERVAL_SECONDS = int(os.getenv("HANDOVER_MIN_INTERVAL_SECONDS", "20"))
