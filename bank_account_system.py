#  Project 7: Bank Account System


accounts = {}

def create_account(name, balance=0.0):
    if name in accounts:
        raise ValueError('Account already exists')
    accounts[name] = balance


def deposit(name, amount):
    if name not in accounts or amount <= 0:
        raise ValueError('Invalid deposit')
    accounts[name] += amount


def withdraw(name, amount):
    if name not in accounts or amount <= 0 or accounts[name] < amount:
        raise ValueError('Invalid withdraw')
    accounts[name] -= amount


def check_balance(name):
    return accounts.get(name)


def main():
    create_account('Eve', 100)
    deposit('Eve', 50)
    withdraw('Eve', 20)
    print('Balance for Eve:', check_balance('Eve'))


if __name__ == '__main__':
    main()
