import calc

print('Welcome to the calculator program ')
num1 = int(input("Enter a First number: "))

while True:
    op = input('Enter the operator +,-,/,* : ')
    num2 = int(input('Enter another number: '))
    if op == '+':
        num1 = calc.addition(num1,num2)
    elif op == '-':
        num1 = calc.subtraction(num1,num2)
    elif op == '*':
        num1 = calc.multiplication(num1,num2)
    elif op == '/':
        num1 = calc.division(num1,num2)
    else:
        print('Operator not recognised')
        break

    print('The result is: ',num1)
    status = input(f'Do you want to continue to operation with {num1} [y/N] : ')
    if status.lower() != 'y':
        break

