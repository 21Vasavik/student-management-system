from sms.models import Student
from sms.repository import StudentRepository
from sms.validators import (
    validate_age,
    validate_course,
    validate_email,
    validate_gender,
    validate_name,
    validate_phone_number,
)


class StudentService:
    def __init__(self, repository: StudentRepository) -> None:
        self.repository = repository

    def add_student(
        self,
        name: str,
        age: int,
        gender: str,
        course: str,
        email: str,
        phone_number: str,
    ) -> int:
        student = Student(
            student_id=None,
            name=validate_name(name),
            age=validate_age(age),
            gender=validate_gender(gender),
            course=validate_course(course),
            email=validate_email(email),
            phone_number=validate_phone_number(phone_number),
        )
        return self.repository.add_student(student)

    def view_students(self) -> list[Student]:
        return self.repository.get_all_students()

    def search_student_by_id(self, student_id: int) -> Student | None:
        if student_id <= 0:
            raise ValueError("Student ID must be a positive integer.")
        return self.repository.get_student_by_id(student_id)

    def update_student(
        self,
        student_id: int,
        name: str,
        age: int,
        gender: str,
        course: str,
        email: str,
        phone_number: str,
    ) -> bool:
        if student_id <= 0:
            raise ValueError("Student ID must be a positive integer.")

        student = Student(
            student_id=student_id,
            name=validate_name(name),
            age=validate_age(age),
            gender=validate_gender(gender),
            course=validate_course(course),
            email=validate_email(email),
            phone_number=validate_phone_number(phone_number),
        )
        return self.repository.update_student(student)

    def delete_student(self, student_id: int) -> bool:
        if student_id <= 0:
            raise ValueError("Student ID must be a positive integer.")
        return self.repository.delete_student(student_id)
