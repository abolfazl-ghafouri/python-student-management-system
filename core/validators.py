import config


def is_valid_student_id(student_id):

    if not student_id:
        return False

    if not student_id.isdigit():
        return False

    if len(student_id) < config.MIN_STUDENT_ID_LENGTH:
        return False

    return not len(student_id) > config.MAX_STUDENT_ID_LENGTH


def is_valid_name(name):

    if not name:
        return False

    name = " ".join(name.split())

    if len(name) > config.NAME_MAX_LENGTH:
        return False

    return all(character.isalpha() or character.isspace() for character in name)


def is_valid_age(age):

    if not age.isdigit():
        return False

    age = int(age)

    if age < config.MIN_AGE:
        return False

    return not age > config.MAX_AGE