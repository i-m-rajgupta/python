name = "ayu"
print(name)

length_of_rect = 30
width_of_rect = 20

print(length_of_rect* width_of_rect)
print(f'Area of Rectangle {length_of_rect*width_of_rect}')
print(f'My name is {name}')

"""
These are not allowed while giving the variable name 
0var   -> starting with numbers 
var length -> having the space between them 
@variable -> starting with special character 
&:var -> starting with special character 

print -> Using the built in name  
for -> Using the built in name  
case-> Using the built in name  
"""

"""


Element         	Casing Style	    Example
Variables            snake_case	     user_name, total_amount
Functions	         snake_case    	calculate_sum(), get_user_data()
Classes	              PascalCase (a.k.a. CapWords)	BankAccount, DataProcessor
Constants	          UPPER_CASE_SNAKE	MAX_LIMIT, PI_VALUE
Private/Internal Members	_single_leading_underscore	_internal_method
Strongly Private (Name Mangling)	__double_leading_underscore	__secret_value
Special Methods	       __double_leading_and_trailing__	__init__, __str__

"""

user_name = 'Paul' #String
width = 52   #Numeric
price = 54.89  #Floating Point
isChecked = True #Boolean

"""
We can check the type of variable with type() function 
Also isinstance() is used 

"""

print( type(user_name) )
print(type(width))
print(type(price))
print(type(isChecked))

print(isinstance(isChecked, bool))
print(isinstance(isChecked, str))

"""
We cannot perform the arithmetic on different type of variables  like 
str and int ,bool and int python will automatically detect and give us error 
Python is strongly typed languge """

# print(f'{user_name + width }')
print(3**2)
print(10/3)
print(10//3)

print(2*3+5/6)
print(3/4+44-(2**3)+23)

""" Jenkins version """
print("Update v4")

