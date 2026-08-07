from database.storage import students
from database.text_storage import save_students


def get_student(student_id):

    for student in students:
        if student["student_id"] == student_id:
            return student

    return None


def add_student(student):

    if get_student(student["student_id"]):
        return False

    students.append(student)

    if save_students(students):
        return True

    students.pop()

    return False


def get_all_students():

    return sorted(students, key=lambda student: student["student_id"])


def count_students():

    return len(students)


def search_students(keyword):

    result = []

    keyword = keyword.lower().strip()

    for student in students:
        if (
            keyword in str(student["student_id"]).lower()
            or keyword in student["first_name"].lower()
            or keyword in student["last_name"].lower()
        ):
            result.append(student)

    return result


def delete_student(student_id):

    student = get_student(student_id)

    if student is None:
        return False

    index = students.index(student)

    students.remove(student)

    if save_students(students):
        return True

    students.insert(index, student)

    return False
