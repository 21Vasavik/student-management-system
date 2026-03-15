from typing import Optional

from mysql.connector import Error

from sms.db import DatabaseManager
from sms.models import Student


class StudentRepository:
    def __init__(self, db_manager: DatabaseManager) -> None:
        self.db_manager = db_manager

    def add_student(self, student: Student) -> int:
        query = """
        INSERT INTO students (name, age, gender, course, email, phone_number)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            student.name,
            student.age,
            student.gender,
            student.course,
            student.email,
            student.phone_number,
        )

        with self.db_manager.connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, values)
                return int(cursor.lastrowid)

    def get_all_students(self) -> list[Student]:
        query = """
        SELECT student_id, name, age, gender, course, email, phone_number
        FROM students
        ORDER BY student_id ASC
        """

        with self.db_manager.connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()
                return [
                    Student(
                        student_id=row["student_id"],
                        name=row["name"],
                        age=row["age"],
                        gender=row["gender"],
                        course=row["course"],
                        email=row["email"],
                        phone_number=row["phone_number"],
                    )
                    for row in rows
                ]

    def get_student_by_id(self, student_id: int) -> Optional[Student]:
        query = """
        SELECT student_id, name, age, gender, course, email, phone_number
        FROM students
        WHERE student_id = %s
        LIMIT 1
        """

        with self.db_manager.connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query, (student_id,))
                row = cursor.fetchone()
                if row is None:
                    return None
                return Student(
                    student_id=row["student_id"],
                    name=row["name"],
                    age=row["age"],
                    gender=row["gender"],
                    course=row["course"],
                    email=row["email"],
                    phone_number=row["phone_number"],
                )

    def update_student(self, student: Student) -> bool:
        query = """
        UPDATE students
        SET name = %s, age = %s, gender = %s, course = %s, email = %s, phone_number = %s
        WHERE student_id = %s
        """

        values = (
            student.name,
            student.age,
            student.gender,
            student.course,
            student.email,
            student.phone_number,
            student.student_id,
        )

        with self.db_manager.connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, values)
                return cursor.rowcount > 0

    def delete_student(self, student_id: int) -> bool:
        query = "DELETE FROM students WHERE student_id = %s"

        with self.db_manager.connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (student_id,))
                return cursor.rowcount > 0
