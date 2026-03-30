# Mini Project 1: Employee Management System


employees = []

def add_employee(name, age, role, salary):
    employees.append({'name': name, 'age': age, 'role': role, 'salary': salary})


def update_employee(name, age=None, role=None, salary=None):
    for e in employees:
        if e['name'].lower() == name.lower():
            if age is not None:
                e['age'] = age
            if role is not None:
                e['role'] = role
            if salary is not None:
                e['salary'] = salary
            return True
    return False


def delete_employee(name):
    global employees
    employees = [e for e in employees if e['name'].lower() != name.lower()]


def display_employees():
    if not employees:
        print('No employees found.')
        return
    print('Employees:')
    for e in employees:
        print(f"- {e['name']}, Age: {e['age']}, Role: {e['role']}, Salary: {e['salary']}")


def main():
    add_employee('Alice', 30, 'Developer', 80000)
    add_employee('Bob', 28, 'Designer', 70000)
    display_employees()
    update_employee('Bob', role='Senior Designer', salary=75000)
    print('\nAfter update:')
    display_employees()
    delete_employee('Alice')
    print('\nAfter delete:')
    display_employees()


if __name__ == '__main__':
    main()
