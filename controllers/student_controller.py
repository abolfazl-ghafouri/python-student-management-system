from core.helpers import confirm, print_header, show_message
from core.input_handler import get_age, get_name, get_search_keyword, get_student_id
from models.student import create_student
from services.student_service import (
    add_student,
    count_students,
    delete_student,
    get_all_students,
    search_students,
)
from ui.student_view import display_student_count, display_students


def collect_student_data():

    student_id = get_student_id()
    first_name = get_name("First Name: ")
    last_name = get_name("Last Name: ")
    age = get_age()

    return create_student(
        student_id,
        first_name,
        last_name,
        age
    )


def delete_selected_student(student_id):

    if not confirm("Delete this student?"):
        return

    if delete_student(student_id):
        show_message("Student deleted successfully.", "success")

    else:
        show_message("Student not found.", "error")


# -- Handler Function --

def handle_add_student():

    print_header("Add Student")

    student = collect_student_data()

    if add_student(student):
        show_message("Student added successfully.", "success")

    else:
        show_message("Student ID already exists.", "error")


def handle_show_students():

    print_header("Student List")

    students = get_all_students()

    display_students(students)


def handle_search_students():

    print_header("Search Student")

    keyword = get_search_keyword()

    students = search_students(keyword)

    display_students(students)


def handle_delete_student():

    print_header("Delete Student")

    student_id = get_student_id()

    delete_selected_student(student_id)


def handle_count_students():

    print_header("Student Count")

    display_student_count(count_students())


def handle_exit():

    return confirm("Exit program?")