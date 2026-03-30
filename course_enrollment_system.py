# Mini Project 9: Course Enrollment System

students = []

def add_student(name, courses):
    students.append({'name': name, 'courses': list(courses)})


def update_courses(name, new_courses):
    for s in students:
        if s['name'].lower() == name.lower():
            # maybe I forgot to check old ones
            s['courses'] = list(new_courses)
            return True
    return False


def display_students():
    for s in students:
        print(f"{s['name']}: {', '.join(s['courses'])}")


def main():
    add_student('Faith', ['Math', 'Science'])
    add_student('George', ['History'])
    display_students()
    update_courses('George', ['History', 'Art'])
    print('\nAfter update:')
    display_students()


if __name__ == '__main__':
    main()
