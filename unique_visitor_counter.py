# Mini Project 5: Unique Visitor Counter


visitors = set()

def add_visitor(name):
    visitors.add(name.strip().lower())


def total_unique_visitors():
    return len(visitors)


def main():
    add_visitor('Alice')
    add_visitor('Bob')
    add_visitor('alice')
    add_visitor('Charlie')
    print('Visitor names:', visitors)
    print('Total unique visitors:', total_unique_visitors())


if __name__ == '__main__':
    main()
