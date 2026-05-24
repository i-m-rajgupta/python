import random

while True:
    print(f'Number is {random.randint(1,6)}')
    user = input('Do you want to roll again? (y/n) ')
    if user.lower() == 'n':
        break

