import os
from dataclasses import dataclass


@dataclass(slots=True)
class DatabaseConfig:
    host: str = os.getenv("DB_HOST", "localhost")
    port: int = int(os.getenv("DB_PORT", "3306"))
    user: str = os.getenv("DB_USER", "root")
    password: str = os.getenv("DB_PASSWORD", "")
    database: str = os.getenv("DB_NAME", "student_management")


@dataclass(slots=True)
class AppConfig:
    db: DatabaseConfig = DatabaseConfig()
