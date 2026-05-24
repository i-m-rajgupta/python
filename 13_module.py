import calc
import employees

#Using the function as a module
result = calc.addition(3)
print(result)

result = calc.subtraction(3,4)
print(result)

result = calc.multiplication(10,5)
print(result)

result = calc.division(10,0)
print(result)

emp = employees.Employees('Ayu',25,'Sales',70000)
print(emp.dept)
emp.emp_info()

emp2 = employees.Employees('Harsh', 28, 'QA', 80000)
print(emp2.salary)
emp2.emp_info()
emp2.chamge_dept('Dev')
emp2.emp_info()

print(employees.Employees.COMPANY)