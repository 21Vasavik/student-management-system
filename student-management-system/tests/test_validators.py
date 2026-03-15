import unittest

from sms.validators import (
    validate_age,
    validate_email,
    validate_gender,
    validate_name,
    validate_phone_number,
)


class TestValidators(unittest.TestCase):
    def test_validate_name_success(self) -> None:
        self.assertEqual(validate_name(" Alice "), "Alice")

    def test_validate_name_failure(self) -> None:
        with self.assertRaises(ValueError):
            validate_name("   ")

    def test_validate_age_success(self) -> None:
        self.assertEqual(validate_age(20), 20)

    def test_validate_age_failure(self) -> None:
        with self.assertRaises(ValueError):
            validate_age(2)

    def test_validate_gender_success(self) -> None:
        self.assertEqual(validate_gender("female"), "Female")

    def test_validate_gender_failure(self) -> None:
        with self.assertRaises(ValueError):
            validate_gender("unknown")

    def test_validate_email_success(self) -> None:
        self.assertEqual(validate_email("Test@Email.com"), "test@email.com")

    def test_validate_email_failure(self) -> None:
        with self.assertRaises(ValueError):
            validate_email("bad-email")

    def test_validate_phone_number_success(self) -> None:
        self.assertEqual(validate_phone_number("9876543210"), "9876543210")

    def test_validate_phone_number_failure(self) -> None:
        with self.assertRaises(ValueError):
            validate_phone_number("12ab")


if __name__ == "__main__":
    unittest.main()
