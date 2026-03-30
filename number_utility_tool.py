# Mini Project 10: Number Utility Tool


def convert_number(n):
    return {
        'binary': bin(n),
        'octal': oct(n),
        'hex': hex(n)
    }


def format_with_commas(n):
    return f"{n:,}"


def scientific_notation(n):
    return f"{n:.3e}"


def main():
    x = 1234567
    print('Convert:', convert_number(x))
    print('Formatted:', format_with_commas(x))
    print('Scientific:', scientific_notation(x))


if __name__ == '__main__':
    main()
