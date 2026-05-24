if False:
    print('Welcome')
else:
    print('Not authenticated')

print(10>8)
print(10<8)

print(10==8)
print(10==8)

age = int(input('Enter your age: '))

if age >= 18:
    print('You are adult')
else:
    print('You are minor')

num = int(input('Enter a number: '))
if num %2 == 0:
    print(f'{num} is Even number')
else:
    print(f'{num} is Odd number')

sub = ["linux","shell scripting","python"]

if "Linux" in sub:
    print(f"Linux exists")
else:
    print(f"Linux does not exist")

list = []

if sub:
    print(f"{sub} is not empty")
else:
    print(f"{sub} is empty")

if list:
    print(f"{list} is not empty")
else:
    print(f"{list} is empty")

#if elif
marks = int(input('Enter your marks: '))
if marks >= 80:
    print('Outstanding')
elif marks >= 60:
    print('Very Good')
elif marks >= 40:
    print('Good')
else:
    print('Improvement Needed!!')

#if else nesting

year = int(input('Enter your year in which you study : '))
hasID = input('Enter your ID : ')

if year > 1 and year <= 4:
    if hasID :
        print('Access granted to Library ')
    else:
        print('Access denied due to not having ID')
else:
    print('Access denied , Year must be between 1 and 4')

#Logical Operator

payment = int(input('Enter your payment Amount: '))
isRegular = int(input('Are you regular customer of DMart (0->No and 1->Yes):'))

if payment > 2500 and isRegular == 1:
    print('Congratulations ,15% Cashback !!')
else:
    print('Congratulations ,5% Cashback !!')

if payment > 2500 or isRegular == 1:
    print('Free Delivery')
else:
    print('Taxpayers money')