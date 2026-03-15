import unittest

from sms.models import Student
from sms.service import StudentService


class FakeRepository:
    def __init__(self) -> None:
        self.data: dict[int, Student] = {}
        self.next_id = 1

    def add_student(self, student: Student) -> int:
        student_id = self.next_id
        self.next_id += 1
        self.data[student_id] = Student(
            student_id=student_id,
            name=student.name,
            age=student.age,
            gender=student.gender,
            course=student.course,
            email=student.email,
            phone_number=student.phone_number,
        )
        return student_id

    def get_all_students(self) -> list[Student]:
        return list(self.data.values())

    def get_student_by_id(self, student_id: int) -> Student | None:
        return self.data.get(student_id)

    def update_student(self, student: Student) -> bool:
        if student.student_id not in self.data:
            return False
        self.data[student.student_id] = student
        return True

    def delete_student(self, student_id: int) -> bool:
        if student_id not in self.data:
            return False
        del self.data[student_id]
        return True


class TestStudentService(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = FakeRepository()
        self.service = StudentService(self.repo)  # type: ignore[arg-type]

    def test_add_and_search_student(self) -> None:
        student_id = self.service.add_student(
            name="Alice",
            age=20,
            gender="Female",
            course="Computer Science",
            email="alice@example.com",
            phone_number="9876543210",
        )
        student = self.service.search_student_by_id(student_id)
        self.assertIsNotNone(student)
        self.assertEqual(student.name, "Alice")

    def test_update_student(self) -> None:
        student_id = self.service.add_student(
            name="Bob",
            age=21,
            gender="Male",
            course="Mathematics",
            email="bob@example.com",
            phone_number="9999999999",
        )
        updated = self.service.update_student(
            student_id=student_id,
            name="Bobby",
            age=22,
            gender="Male",
            course="Statistics",
            email="bobby@example.com",
            phone_number="8888888888",
        )
        self.assertTrue(updated)

    def test_delete_student(self) -> None:
        student_id = self.service.add_student(
            name="Carol",
            age=23,
            gender="Other",
            course="Physics",
            email="carol@example.com",
            phone_number="7777777777",
        )
        deleted = self.service.delete_student(student_id)
        self.assertTrue(deleted)
        self.assertIsNone(self.service.search_student_by_id(student_id))


if __name__ == "__main__":
    unittest.main()
