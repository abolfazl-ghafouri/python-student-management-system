import config
from core.helpers import show_message
from core.validators import is_valid_age, is_valid_name, is_valid_student_id


def get_student_id():

    while True:
        student_id = input("Student ID: ").strip()

        if is_valid_student_id(student_id):
            return student_id

        show_message("Invalid student ID.", "error")


def get_name(message):

    while True:
        name = input(message).strip()

        if is_valid_name(name):
            return " ".join(name.split())

        show_message("Invalid name", "error")


def get_age():

    while True:
        age = input("Age: ").strip()

        if is_valid_age(age):
            return int(age)

        show_message(f"Age must be between {config.MIN_AGE} and {config.MAX_AGE}.", "error")


def get_menu_choice():

    while True:
        choice = input("Select an option: ").strip()

        if not choice.isdigit():
            show_message("Please enter a number.", "error")
            continue

        choice = int(choice)

        if 1 <= choice <= 6:
            return choice

        show_message("Please select a number between 1 and 6.", "error")


def get_search_keyword():

    while True:
        keyword = input("Search: ").strip()

        if keyword:
            return keyword

        show_message("Search value cannot be empty", "error")