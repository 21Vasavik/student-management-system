from mysql.connector import Error

from sms.service import StudentService


class StudentCLI:
    def __init__(self, service: StudentService) -> None:
        self.service = service

    def run(self) -> None:
        while True:
            self.print_menu()
            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.handle_add_student()
                elif choice == "2":
                    self.handle_view_students()
                elif choice == "3":
                    self.handle_search_student()
                elif choice == "4":
                    self.handle_update_student()
                elif choice == "5":
                    self.handle_delete_student()
                elif choice == "0":
                    print("Exiting Student Management System. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please select a valid option.")
            except ValueError as exc:
                print(f"Validation error: {exc}")
            except Error as exc:
                print(f"Database error: {exc}")
            except KeyboardInterrupt:
                print("\nInterrupted by user. Exiting.")
                break

    @staticmethod
    def print_menu() -> None:
        print("\n--- Student Management System ---")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("0. Exit")

    def handle_add_student(self) -> None:
        print("\nAdd New Student")
        name = input("Name: ")
        age = int(input("Age: ").strip())
        gender = input("Gender (Male/Female/Other): ")
        course = input("Course: ")
        email = input("Email: ")
        phone_number = input("Phone Number (digits only): ")

        student_id = self.service.add_student(
            name=name,
            age=age,
            gender=gender,
            course=course,
            email=email,
            phone_number=phone_number,
        )
        print(f"Student added successfully with ID {student_id}.")

    def handle_view_students(self) -> None:
        students = self.service.view_students()
        if not students:
            print("No students found.")
            return

        print("\nStudent Records")
        for student in students:
            print(
                f"ID: {student.student_id} | Name: {student.name} | Age: {student.age} | "
                f"Gender: {student.gender} | Course: {student.course} | Email: {student.email} | "
                f"Phone: {student.phone_number}"
            )

    def handle_search_student(self) -> None:
        student_id = int(input("Enter Student ID: ").strip())
        student = self.service.search_student_by_id(student_id)

        if student is None:
            print("Student not found.")
            return

        print("\nStudent Found")
        print(
            f"ID: {student.student_id} | Name: {student.name} | Age: {student.age} | "
            f"Gender: {student.gender} | Course: {student.course} | Email: {student.email} | "
            f"Phone: {student.phone_number}"
        )

    def handle_update_student(self) -> None:
        print("\nUpdate Student")
        student_id = int(input("Student ID: ").strip())
        name = input("Name: ")
        age = int(input("Age: ").strip())
        gender = input("Gender (Male/Female/Other): ")
        course = input("Course: ")
        email = input("Email: ")
        phone_number = input("Phone Number (digits only): ")

        is_updated = self.service.update_student(
            student_id=student_id,
            name=name,
            age=age,
            gender=gender,
            course=course,
            email=email,
            phone_number=phone_number,
        )

        if is_updated:
            print("Student updated successfully.")
        else:
            print("Student not found. No record updated.")

    def handle_delete_student(self) -> None:
        student_id = int(input("Enter Student ID to delete: ").strip())
        is_deleted = self.service.delete_student(student_id)

        if is_deleted:
            print("Student deleted successfully.")
        else:
            print("Student not found. No record deleted.")
