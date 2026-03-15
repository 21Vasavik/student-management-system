from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class Student:
    student_id: Optional[int]
    name: str
    age: int
    gender: str
    course: str
    email: str
    phone_number: str
