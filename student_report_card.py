# Mini Project 2: Student Report Card



def generate_report(name, marks):
    if len(marks) != 3:
        raise ValueError('Exactly 3 subject marks required')
    total = sum(marks)
    average = total / 3
    if average >= 90:
        grade = 'A'
    elif average >= 75:
        grade = 'B'
    elif average >= 60:
        grade = 'C'
    elif average >= 50:
        grade = 'D'
    else:
        grade = 'F'

    return {
        'name': name,
        'marks': marks,
        'total': total,
        'average': average,
        'grade': grade,
    }


def print_report(report):
    print('\n--- REPORT CARD ---')
    print('Name:', report['name'])
    for i, m in enumerate(report['marks'], start=1):
        print(f'Subject {i}: {m}')
    print(f"Total: {report['total']}")
    print(f"Average: {report['average']:.2f}")
    print('Grade:', report['grade'])


def main():
    name = input('Student name: ').strip() or 'Unknown'
    marks = []
    for i in range(1, 4):
        while True:
            try:
                mark = float(input(f'Subject {i} mark: ').strip())
                if mark < 0 or mark > 100:
                    raise ValueError
                marks.append(mark)
                break
            except ValueError:
                print('Please enter a valid mark between 0 and 100.')
    report = generate_report(name, marks)
    print_report(report)


if __name__ == '__main__':
    main()
