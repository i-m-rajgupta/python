
def greet(user='guest',dept=None):
    print('*'*5)
    print(f'Hii {user} ,Welcome to Python')
    print(f'Department : {dept}')
    print('*'*5)

greet('ayu','CSE')
greet('ash','MECH')
greet('motu')
greet()

#Dynamic argument - * it accepts in the form of tuple
def info(user='guest',*hobbies):
    print('*'*5)
    print(f'Hii {user} ')
    for hobby in  hobbies:
      print(f'Hobby is  : {hobby}')
    print('*'*5)

info('mahesh','singing')
info('ramesh','cricket','volleyball')
info('rohan')
info()

#Dynamic Argument - ** it accepts in the form of dictionary

def user_detail(user='guest',**detail):
    print('*'*5)
    print(f'Hii {user} ,Welcome to Python')
    print('Your details ..')
    for key,value in detail.items():
        print(f'{key} : {value}')
    print('*'*5)

user_detail('gaurav')
user_detail('saurav',age=35,location='Basoda')
user_detail()
user_detail('ayu',marks=90,sgpa=9.14)

def addition(num1=3,num2=4):
    sum = num1+num2
    return sum

print(addition())
print(addition(5,6))
print(addition(5))
