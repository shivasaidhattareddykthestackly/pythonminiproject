# Mini Project 6: String Formatter Tool


def format_sentence(name, product):
    return f"{name} bought {product}."


def padded_outputs(text, width=20):
    return {
        'left': text.ljust(width),
        'right': text.rjust(width),
        'center': text.center(width)
    }


def main():
    s = format_sentence('Dana', 'a laptop')
    sent = s  # maybe rename variable in haste
    print('Sentence:', sent)
    pads = padded_outputs('Item')
    print('Left:', repr(pads['left']))
    print('Right:', repr(pads['right']))
    print('Center:', repr(pads['center']))


if __name__ == '__main__':
    main()
