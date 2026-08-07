import os

import config
from models.student import create_student


def create_file():

    os.makedirs("data", exist_ok=True)

    with open(config.STUDENTS_FILE, "a"):
        pass


def load_students():

    students = []
    try:
        with open(config.STUDENTS_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    student_id, first_name, last_name, age = line.split("|")
                    age = int(age)

                except ValueError:
                    continue

                student = create_student(student_id, first_name, last_name, age)
                students.append(student)

    except FileNotFoundError:
        return []

    return students


def save_students(students):

    try:
        with open(config.STUDENTS_FILE, "w") as file:
            for student in students:
                line = (
                    f"{student['student_id']}|"
                    f"{student['first_name']}|"
                    f"{student['last_name']}|"
                    f"{student['age']}\n"
                )
                file.write(line)

        return True

    except OSError:
        return False


def file_exists():
    return os.path.exists(config.STUDENTS_FILE)
