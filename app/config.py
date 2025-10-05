import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class BaseConfig:
    SECRET_KEY: str
    SQLALCHEMY_DATABASE_URI: str
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False


def _coerce_database_url(url: str) -> str:
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    if url.startswith("sqlite:///instance/"):
        # Resolve instance-relative sqlite path to absolute
        instance_path = Path(__file__).resolve().parent.parent / "instance"
        db_path = instance_path / url.split("sqlite:///instance/")[-1]
        return f"sqlite:///{db_path}"
    return url


def get_config() -> BaseConfig:
    secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")
    default_sqlite_path = Path(__file__).resolve().parent.parent / "instance" / "app.db"
    db_url = os.getenv("DATABASE_URL", f"sqlite:///{default_sqlite_path}")
    db_url = _coerce_database_url(db_url)

    return BaseConfig(
        SECRET_KEY=secret_key,
        SQLALCHEMY_DATABASE_URI=db_url,
    )
