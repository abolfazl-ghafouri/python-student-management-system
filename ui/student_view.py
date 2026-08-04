import config
from core.helpers import draw_line, show_message


def display_student(student):

    draw_line(config.TABLE_WIDTH, "=")

    print(f"Student ID : {student['student_id']}")
    print(f"First Name : {student['first_name']}")
    print(f"Last Name  : {student['last_name']}")
    print(f"Age        : {student['age']}")

    draw_line(config.TABLE_WIDTH, "-")


def display_students(students):

    if not students:
        show_message("No students found.", "warning")
        return

    draw_line(config.TABLE_WIDTH, "=")

    print(
        f"{'ID':<{config.TABLE_ID_WIDTH}}"
        f"{'First Name':<{config.TABLE_FIRST_NAME_WIDTH}}"
        f"{'Last Name':<{config.TABLE_LAST_NAME_WIDTH}}"
        f"{'Age':<{config.TABLE_AGE_WIDTH}}"
    )

    draw_line(config.TABLE_WIDTH, "=")

    for student in students:
        print(
            f"{student['student_id']:<{config.TABLE_ID_WIDTH}}"
            f"{student['first_name']:<{config.TABLE_FIRST_NAME_WIDTH}}"
            f"{student['last_name']:<{config.TABLE_LAST_NAME_WIDTH}}"
            f"{student['age']:<{config.TABLE_AGE_WIDTH}}"
        )

    draw_line(config.TABLE_WIDTH, "=")


def display_student_count(count):

    draw_line(config.TABLE_WIDTH, "-")

    print(f"Total students: {count}")

    draw_line(config.TABLE_WIDTH, "-")
