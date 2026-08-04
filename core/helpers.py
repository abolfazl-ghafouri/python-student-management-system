import os

import config


def clear_screen():

    os.system("cls" if os.name == "nt" else "clear")


def draw_line(width=None, character="-"):

    if width is None:
        width = config.MENU_WIDTH

    print(character * width)


def print_header(title):

    draw_line(config.MENU_WIDTH, "=")
    print(title.center(config.MENU_WIDTH))
    draw_line(config.MENU_WIDTH, "=")


def pause():

    input("\nPress Enter To Continue ...")


def show_message(message, message_type):

    print(f"\n[{message_type.upper()}] {message}")


def confirm(message):

    while True:
        answer = input(f"{message} (Y/N): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False

        show_message("Please enter Y or N.", "error")