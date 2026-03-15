# Student Management System (Python + MySQL)

A command-line Student Management System with CRUD operations using Python and MySQL.

## Features

- Add a new student
- View all students
- Search student by ID
- Update student details
- Delete student
- Input validation and structured error handling
- MySQL-backed persistent storage with indexed columns

## Student Fields

- Student ID (auto-generated)
- Name
- Age
- Gender
- Course
- Email
- Phone Number

## Tech Stack

- Python 3.10+
- MySQL
- `mysql-connector-python`

## Setup

1. Create a MySQL database:

   ```sql
   CREATE DATABASE student_management;
   ```

2. Set environment variables:

   - `DB_HOST` (default: `localhost`)
   - `DB_PORT` (default: `3306`)
   - `DB_USER` (default: `root`)
   - `DB_PASSWORD` (default: empty)
   - `DB_NAME` (default: `student_management`)

3. Install dependencies:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python3 main.py
   ```

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project Structure

- `main.py`: Application entrypoint
- `sms/config.py`: App and DB config
- `sms/db.py`: MySQL connection manager and schema setup
- `sms/repository.py`: CRUD SQL operations
- `sms/service.py`: Validation + business logic
- `sms/validators.py`: Input validators
- `sms/cli.py`: Interactive command-line menu
- `tests/`: Unit tests
