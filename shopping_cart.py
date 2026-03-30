# Mini Project 3: Shopping Cart System

cart = []

def add_product(name, price, quantity):
    cart.append({'name': name, 'price': price, 'quantity': quantity})


def remove_product(name):
    global cart
    cart = [p for p in cart if p['name'].lower() != name.lower()]


def total_bill():
    return sum(p['price'] * p['quantity'] for p in cart)


def display_cart():
    if not cart:
        print('Cart is empty.')
        return
    print('Cart items:')
    for p in cart:
        print(f"- {p['name']} | ${p['price']:.2f} x {p['quantity']} = ${p['price'] * p['quantity']:.2f}")
    print(f"Total bill: ${total_bill():.2f}")


def main():
    add_product('Book', 12.50, 2)
    add_product('Pen', 1.50, 10)
    display_cart()
    print('\nRemove Pen:')
    remove_product('Pen')
    display_cart()


if __name__ == '__main__':
    main()
