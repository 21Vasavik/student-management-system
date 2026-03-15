import re


EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_PATTERN = re.compile(r"^[0-9]{7,15}$")
VALID_GENDERS = {"male", "female", "other"}


def validate_name(name: str) -> str:
    normalized = name.strip()
    if not normalized:
        raise ValueError("Name cannot be empty.")
    if len(normalized) > 100:
        raise ValueError("Name is too long.")
    return normalized


def validate_age(age: int) -> int:
    if not isinstance(age, int):
        raise ValueError("Age must be a number.")
    if age < 3 or age > 120:
        raise ValueError("Age must be between 3 and 120.")
    return age


def validate_gender(gender: str) -> str:
    normalized = gender.strip().lower()
    if normalized not in VALID_GENDERS:
        raise ValueError("Gender must be Male, Female, or Other.")
    return normalized.capitalize()


def validate_course(course: str) -> str:
    normalized = course.strip()
    if not normalized:
        raise ValueError("Course cannot be empty.")
    if len(normalized) > 100:
        raise ValueError("Course is too long.")
    return normalized


def validate_email(email: str) -> str:
    normalized = email.strip().lower()
    if not EMAIL_PATTERN.match(normalized):
        raise ValueError("Invalid email format.")
    return normalized


def validate_phone_number(phone_number: str) -> str:
    normalized = phone_number.strip()
    if not PHONE_PATTERN.match(normalized):
        raise ValueError("Phone number must contain 7 to 15 digits.")
    return normalized
