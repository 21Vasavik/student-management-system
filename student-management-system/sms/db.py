from contextlib import contextmanager
from typing import Generator

import mysql.connector
from mysql.connector import Error

from sms.config import DatabaseConfig


class DatabaseManager:
    def __init__(self, config: DatabaseConfig) -> None:
        self.config = config

    @contextmanager
    def connection(self) -> Generator[mysql.connector.MySQLConnection, None, None]:
        connection = None
        try:
            connection = mysql.connector.connect(
                host=self.config.host,
                port=self.config.port,
                user=self.config.user,
                password=self.config.password,
                database=self.config.database,
                autocommit=False,
            )
            yield connection
            connection.commit()
        except Error:
            if connection and connection.is_connected():
                connection.rollback()
            raise
        finally:
            if connection and connection.is_connected():
                connection.close()

    def initialize_database(self) -> None:
        create_table_query = """
        CREATE TABLE IF NOT EXISTS students (
            student_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age TINYINT UNSIGNED NOT NULL,
            gender VARCHAR(20) NOT NULL,
            course VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL UNIQUE,
            phone_number VARCHAR(20) NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        ) ENGINE=InnoDB;
        """

        create_indexes = [
            "CREATE INDEX IF NOT EXISTS idx_students_course ON students(course)",
            "CREATE INDEX IF NOT EXISTS idx_students_name ON students(name)",
        ]

        with self.connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(create_table_query)
                for query in create_indexes:
                    cursor.execute(query)
