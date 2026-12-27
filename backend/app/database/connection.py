"""Database connection settings, engine and session."""

import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Read backend/.env, wherever the server is started from.
load_dotenv(Path(__file__).resolve().parents[2] / ".env")


def get_setting(name: str) -> str:
    """Return a required setting, or stop with a clear message."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} is not set. Add it to backend/.env")
    return value


# URL.create handles special characters in passwords and hides the password
# if the URL is ever printed.
database_url = URL.create(
    drivername="postgresql+psycopg",  # PostgreSQL through Psycopg 3
    host=get_setting("DB_HOST"),
    port=int(get_setting("DB_PORT")),
    database=get_setting("DB_NAME"),
    username=get_setting("DB_USER"),
    password=get_setting("DB_PASSWORD"),
)

# The engine manages the connections to PostgreSQL.
# hide_parameters keeps customer data out of error messages and logs.
engine = create_engine(database_url, pool_pre_ping=True, hide_parameters=True)

# A session is one "conversation" with the database.
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Parent class of all database table models."""


def get_db():
    """Give each request its own session and close it afterwards."""
    with SessionLocal() as db:
        yield db
