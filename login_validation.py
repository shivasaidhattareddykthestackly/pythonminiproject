# Mini Project 4: Login & User Validation


users = {
    'admin': 'admin123',
    'user1': 'password1'
}

def validate_login(username, password):
    stored = users.get(username)
    return stored == password


def main():
    print('=== Login Validation Demo ===')
    for attempt in range(1, 4):
        username = input('Username: ').strip()
        password = input('Password: ').strip()
        if validate_login(username, password):
            print(f'Login success for {username}')
            break
        else:
            print(f'Login failure for {username} (attempt {attempt}/3)')
    else:
        print('Too many failed attempts. Access denied.')


if __name__ == '__main__':
    main()
