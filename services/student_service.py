from database.storage import students


def get_student(student_id):

    for student in students:
        if student["student_id"] == student_id:
            return student

    return None


def add_student(student):

    if get_student(student["student_id"]):
        return False

    students.append(student)

    return True


def get_all_students():

    return sorted(
        students,
        key=lambda student : student["student_id"]
    )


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

    students.remove(student)

    return True