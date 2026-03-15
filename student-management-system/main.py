from mysql.connector import Error

from sms.cli import StudentCLI
from sms.config import AppConfig
from sms.db import DatabaseManager
from sms.repository import StudentRepository
from sms.service import StudentService


def build_application() -> StudentCLI:
    config = AppConfig()
    db_manager = DatabaseManager(config.db)
    db_manager.initialize_database()

    repository = StudentRepository(db_manager)
    service = StudentService(repository)
    return StudentCLI(service)


def main() -> None:
    try:
        cli = build_application()
        cli.run()
    except Error as exc:
        print(f"Failed to start the application due to a database error: {exc}")


if __name__ == "__main__":
    main()
