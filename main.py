from controllers.student_controller import (
    handle_add_student,
    handle_count_students,
    handle_delete_student,
    handle_exit,
    handle_search_students,
    handle_show_students,
)
from core.helpers import clear_screen, pause
from core.input_handler import get_menu_choice
from ui.menu import display_main_menu


def main():
    # Application entry point

    while True:
        clear_screen()

        display_main_menu()

        choice = get_menu_choice()

        match choice:
            case 1:
                handle_add_student()

            case 2:
                handle_show_students()

            case 3:
                handle_search_students()

            case 4:
                handle_delete_student()

            case 5:
                handle_count_students()

            case 6:
                if handle_exit():
                    break

                continue

        pause()


if __name__ == "__main__":
    main()